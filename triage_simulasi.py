import heapq


class TaskPriorityQueue:
    """Min-Heap Priority Queue dengan tie-breaker FIFO (urutan kedatangan)."""

    def __init__(self):
        self._heap = []
        self._arrival_counter = 0

    def push(self, level: int, name: str) -> None:
        """Memasukkan pasien ke antrean. Level lebih kecil = prioritas lebih tinggi."""
        self._arrival_counter += 1
        entry = (level, self._arrival_counter, name)
        heapq.heappush(self._heap, entry)

    def peek_next_patient(self):
        """Menampilkan pasien paling kritis berikutnya tanpa menghapusnya (O(1))."""
        if not self._heap:
            return None
        level, arrival, name = self._heap[0]
        return {
            "level": level,
            "arrival": arrival,
            "name": name,
        }

    def extract_min(self):
        """Mengeluarkan dan mengembalikan pasien dengan prioritas tertinggi."""
        if not self._heap:
            return None
        level, arrival, name = heapq.heappop(self._heap)
        return {
            "level": level,
            "arrival": arrival,
            "name": name,
        }

    def is_empty(self) -> bool:
        return len(self._heap) == 0

    def __len__(self) -> int:
        return len(self._heap)

    def print_tree(self) -> None:
        """Menampilkan struktur Min-Heap top-down (akar di atas, cabang ke bawah)."""
        if not self._heap:
            print("(Heap kosong)")
            return

        nodes = [
            f"[{i}]L{lvl}#{arr}:{nama.split(' - ')[0]}"
            for i, (lvl, arr, nama) in enumerate(self._heap)
        ]
        n = len(nodes)
        levels = []
        idx = 0
        depth = 0
        while idx < n:
            count = 2 ** depth
            levels.append(nodes[idx : idx + count])
            idx += count
            depth += 1

        max_width = max(len(lbl) for lbl in nodes) + 2
        total_levels = len(levels)

        for lvl_idx, level_nodes in enumerate(levels):
            span = 2 ** (total_levels - lvl_idx - 1)
            cell_width = span * max_width

            line = "".join(lbl.center(cell_width) for lbl in level_nodes)
            print(line.rstrip())

            if lvl_idx < total_levels - 1:
                next_nodes = levels[lvl_idx + 1]
                branch_line = ""
                for i in range(len(level_nodes)):
                    left_idx = 2 * i
                    right_idx = left_idx + 1
                    has_left = left_idx < len(next_nodes)
                    has_right = right_idx < len(next_nodes)

                    half = cell_width // 2
                    quarter = max(1, half // 2)
                    if has_left and has_right:
                        seg = (
                            " " * quarter
                            + "┌"
                            + "─" * max(0, half - quarter - 1)
                            + "┴"
                            + "─" * max(0, half - quarter - 1)
                            + "┐"
                            + " " * quarter
                        )
                    elif has_left:
                        seg = (
                            " " * quarter
                            + "┌"
                            + "─" * max(0, half - quarter - 1)
                            + "┘"
                            + " " * half
                        )
                    else:
                        seg = " " * cell_width
                    branch_line += seg.center(cell_width)
                print(branch_line.rstrip())


if __name__ == "__main__":
    antrean_igd = TaskPriorityQueue()

    pasien_masuk = [
        (3, "Andi - Demam Tinggi"),
        (5, "Budi - Flu Ringan"),
        (1, "Citra - Serangan Jantung"),
        (2, "Deni - Patah Tulang"),
        (4, "Eka - Luka Ringan"),
        (1, "Fajar - Sesak Napas Berat"),
    ]

    print("=== Memasukkan Pasien ke Antrean IGD ===")
    for level, nama in pasien_masuk:
        antrean_igd.push(level, nama)
        print(f"Masuk: Level {level} | {nama}")

    print("\n=== Struktur Pohon Setelah Semua Pasien Masuk ===")
    antrean_igd.print_tree()

    print("\n=== Peek Pasien Paling Kritis (Tanpa Menghapus) ===")
    print(antrean_igd.peek_next_patient())

    print("\n=== Melayani 2 Pasien Paling Kritis (extract_min) ===")
    keluar_1 = antrean_igd.extract_min()
    keluar_2 = antrean_igd.extract_min()
    print("Keluar 1:", keluar_1)
    print("Keluar 2:", keluar_2)

    print("\n=== Struktur Pohon Setelah 2x Extract ===")
    antrean_igd.print_tree()

    print("\n=== Peek Pasien Berikutnya Setelah 2x Extract ===")
    print(antrean_igd.peek_next_patient())

    print("\n=== Sisa Pasien di Antrean (Urutan Keluar) ===")
    while not antrean_igd.is_empty():
        print("Keluar:", antrean_igd.extract_min())