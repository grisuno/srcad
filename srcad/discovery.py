"""Evolutionary discovery engine with episodic (MAP-Elites style) memory."""

from __future__ import annotations

import zlib
from collections import deque

import numpy as np

from . import conway, metrics


class EpisodicArchive:
    def __init__(self, alive_bins: int = 8, entropy_bins: int = 8,
                 coherence_bins: int = 4):
        self.alive_bins = alive_bins
        self.entropy_bins = entropy_bins
        self.coherence_bins = coherence_bins
        self.entries: dict[tuple[int, int, int], dict] = {}
        self.last_added = None

    def key(self, alive: float, entropy: float, coherence: float = 0.0):
        ka = min(int(alive * self.alive_bins), self.alive_bins - 1)
        ke = min(int(entropy * self.entropy_bins), self.entropy_bins - 1)
        kc = min(int(coherence * self.coherence_bins), self.coherence_bins - 1)
        return (ka, ke, kc)

    def offer(self, seed, score: float, meta: dict) -> bool:
        k = self.key(meta["alive"], meta["entropy"], meta.get("coherence", 0.0))
        cur = self.entries.get(k)
        if cur is None or score > cur["score"]:
            self.entries[k] = {
                "seed": np.asarray(seed, dtype=bool).copy(),
                "score": float(score),
                "meta": dict(meta),
            }
            self.last_added = self.entries[k]["seed"].copy()
            return True
        return False

    def sample(self, rng, n: int):
        items = list(self.entries.values())
        if not items or n <= 0:
            return []
        idx = rng.integers(0, len(items), size=n)
        return [items[i] for i in idx]

    def best(self):
        if not self.entries:
            return None
        return max(self.entries.values(), key=lambda e: e["score"])

    def top(self, k: int):
        return sorted(self.entries.values(), key=lambda e: -e["score"])[:k]

    def __len__(self):
        return len(self.entries)


class DiscoveryEngine:
    def __init__(
        self,
        universes: int = 16,
        height: int = 96,
        width: int = 96,
        horizon: int = 120,
        density: float = 0.3,
        elite_frac: float = 0.25,
        mutation_rate: float = 0.01,
        immigrant_rate: float = 0.3,
        block_size: int = 8,
        seed=None,
        wrap: bool = False,
    ):
        self.rng = np.random.default_rng(seed)
        self.n = max(1, int(universes))
        self.height = int(height)
        self.width = int(width)
        self.horizon = max(1, int(horizon))
        self.density = float(density)
        self.elite_frac = float(elite_frac)
        self.mutation_rate = float(mutation_rate)
        self.immigrant_rate = float(immigrant_rate)
        self.block_size = int(block_size)
        self.wrap = bool(wrap)

        self.population = conway.batch_random(
            self.n, self.height, self.width, self.density, self.rng
        )
        self.current_seed = self.population.copy()
        self.age = np.zeros(self.n, dtype=np.int64)
        self.horizon_i = self.horizon + self.rng.integers(0, self.horizon, size=self.n)
        self.fingerprint = self._fingerprints(self.current_seed)
        self.score = np.zeros(self.n)
        self.alive_acc = np.zeros(self.n)
        self.delta_acc = np.zeros(self.n)
        self.entropy_acc = np.zeros(self.n)
        self.coherence_acc = np.zeros(self.n)

        self.archive = EpisodicArchive()
        self.evaluations = 0
        self.best_score = 0.0
        self.best_seed = None
        self.generation = 0
        self.history = deque(maxlen=4096)

    @staticmethod
    def _fingerprints(seeds):
        return np.array(
            [
                zlib.crc32(np.packbits(np.asarray(s, dtype=np.uint8)).tobytes())
                & 0xFFFFFFFF
                for s in seeds
            ],
            dtype=np.uint64,
        )

    def species_count(self) -> int:
        return int(len(np.unique(self.fingerprint)))

    def step(self):
        prev = self.population
        self.population = conway.step(self.population, wrap=self.wrap)
        m = metrics.summarize(self.population, prev, self.block_size)
        self.age += 1
        self.alive_acc += m["alive"]
        self.delta_acc += m["delta"]
        self.entropy_acc += m["entropy"]
        self.coherence_acc += m["coherence"]
        self.score = m["score"]
        self.generation += 1
        done = np.flatnonzero(self.age >= self.horizon_i)
        if len(done):
            self._complete(done)

    def _complete(self, idx):
        finished = []
        for i in idx:
            h = float(self.horizon_i[i])
            alive = float(self.alive_acc[i] / h)
            delta = float(self.delta_acc[i] / h)
            entropy = float(self.entropy_acc[i] / h)
            coherence = float(self.coherence_acc[i] / h)
            score = float(metrics.crystallization(alive, delta, entropy, coherence))
            meta = {
                "alive": alive,
                "delta": delta,
                "entropy": entropy,
                "coherence": coherence,
                "generation": int(self.generation),
            }
            self.archive.offer(self.current_seed[i], score, meta)
            self.evaluations += 1
            self.history.append((self.evaluations, score, alive, entropy))
            if score > self.best_score:
                self.best_score = score
                self.best_seed = self.current_seed[i].copy()
            finished.append((i, score))
        self._breed([i for i, _ in finished])

    def _elite_pool(self, k: int):
        pool = []
        best = self.archive.best()
        if best is not None:
            pool.append(best["seed"])
        pool.extend(e["seed"] for e in self.archive.sample(self.rng, max(1, k // 2)))
        order = np.argsort(-self.score)[: max(1, k)]
        pool.extend(self.population[i].copy() for i in order)
        return pool

    def _breed(self, idx):
        k = len(idx)
        archive_samples = self.archive.sample(self.rng, max(1, k))
        top = np.argsort(-self.score)[: max(1, k)]
        for i in idx:
            r = self.rng.random()
            if r < self.immigrant_rate:
                base = conway.random_seed(
                    self.height, self.width, self.density, self.rng
                )
            elif archive_samples and r < self.immigrant_rate + 0.6:
                pick = archive_samples[int(self.rng.integers(len(archive_samples)))]
                base = pick["seed"].copy()
            elif r < self.immigrant_rate + 0.85:
                base = self.population[top[int(self.rng.integers(len(top)))]].copy()
            else:
                base = self.population[int(self.rng.integers(self.n))].copy()
            self.population[i] = base
            self._mutate(i)
            self.age[i] = 0
            self.horizon_i[i] = self.horizon + int(self.rng.integers(0, self.horizon))
            self.score[i] = 0.0
            self.alive_acc[i] = 0.0
            self.delta_acc[i] = 0.0
            self.entropy_acc[i] = 0.0
            self.coherence_acc[i] = 0.0
            self.current_seed[i] = self.population[i].copy()
            self.fingerprint[i] = self._fingerprints(self.current_seed[i:i + 1])[0]

    def _mutate(self, i: int):
        g = self.population[i]
        rng = self.rng
        flips = rng.random(g.shape) < self.mutation_rate
        g ^= flips
        if rng.random() < 0.5:
            h = int(rng.integers(3, 9))
            w = int(rng.integers(3, 9))
            h = min(h, self.height)
            w = min(w, self.width)
            x = int(rng.integers(0, self.height - h + 1))
            y = int(rng.integers(0, self.width - w + 1))
            if rng.random() < 0.5:
                g[x:x + h, y:y + w] = rng.random((h, w)) < self.density
            else:
                donors = self.archive.sample(self.rng, 1)
                if donors:
                    donor = donors[0]["seed"]
                    dx = int(rng.integers(0, max(1, donor.shape[0] - h + 1)))
                    dy = int(rng.integers(0, max(1, donor.shape[1] - w + 1)))
                    g[x:x + h, y:y + w] = donor[dx:dx + h, dy:dy + w]
        alive = float(g.mean())
        if alive > 0.6:
            kill = rng.random(g.shape) < (alive - 0.6) * 0.5
            g &= ~kill
        elif alive < 0.02:
            g |= rng.random(g.shape) < 0.05

    def resize(self, n: int):
        n = max(1, int(n))
        if n == self.n:
            return
        if n < self.n:
            self.population = self.population[:n].copy()
            self.current_seed = self.current_seed[:n].copy()
            self.age = self.age[:n].copy()
            self.horizon_i = self.horizon_i[:n].copy()
            self.fingerprint = self.fingerprint[:n].copy()
            self.score = self.score[:n].copy()
            self.alive_acc = self.alive_acc[:n].copy()
            self.delta_acc = self.delta_acc[:n].copy()
            self.entropy_acc = self.entropy_acc[:n].copy()
            self.coherence_acc = self.coherence_acc[:n].copy()
        else:
            extra = n - self.n
            fresh = conway.batch_random(
                extra, self.height, self.width, self.density, self.rng
            )
            self.population = np.concatenate([self.population, fresh])
            self.current_seed = np.concatenate([self.current_seed, fresh.copy()])
            self.age = np.concatenate([self.age, np.zeros(extra, dtype=np.int64)])
            self.horizon_i = np.concatenate([
                self.horizon_i,
                self.horizon + self.rng.integers(0, self.horizon, size=extra),
            ])
            self.fingerprint = np.concatenate([
                self.fingerprint, self._fingerprints(fresh)
            ])
            self.score = np.concatenate([self.score, np.zeros(extra)])
            self.alive_acc = np.concatenate([self.alive_acc, np.zeros(extra)])
            self.delta_acc = np.concatenate([self.delta_acc, np.zeros(extra)])
            self.entropy_acc = np.concatenate([self.entropy_acc, np.zeros(extra)])
            self.coherence_acc = np.concatenate([self.coherence_acc, np.zeros(extra)])
        self.n = n

    def snapshot(self):
        return {
            "population": self.population,
            "score": self.score,
            "age": self.age,
            "generation": self.generation,
            "evaluations": self.evaluations,
            "archive_size": len(self.archive),
            "best_score": self.best_score,
            "universes": self.n,
            "species": self.species_count(),
        }
