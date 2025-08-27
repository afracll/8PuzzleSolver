from queue import Queue
from copy import deepcopy

class Node:
    def __init__(self, puzzle, parent=None, move=""):
        # Düğümün temsil ettiği puzzle durumu
        self.state = puzzle
        # Bu düğümün geldiği ebeveyn düğüm
        self.parent = parent
        # Düğümün derinliği (başlangıçtan itibaren kaç hamle yapılmış)
        self.depth = 0
        # Eğer kök düğümse
        if parent is None:
            self.depth = 0
            self.moves = move
        else:
            # Derinlik bir artırılır, hareket dizisi güncellenir
            self.depth = parent.depth + 1
            self.moves = parent.moves + move

    def goalState(self):
        # Puzzle hedef durumda mı kontrol eder
        return self.state.checkPuzzle()

    def succ(self):
        # Geçerli durumdan elde edilebilecek geçerli komşuları üretir
        succs = Queue()
        for m in self.state.moves:
            p = deepcopy(self.state)
            p.doMove(m)
            if p.zero != self.state.zero:
                succs.put(Node(p, self, m))
        return succs

    def costHeur(self, heuristic):
        # Heuristik türüne göre maliyeti hesaplar
        return self.nWrongTiles() if heuristic == 0 else self.manhattanDistance()

    def nWrongTiles(self):
        # Hedefte olması gereken yerde olmayan taş sayısını hesaplar
        result = 0
        count = 1
        for i in range(self.state.size):
            for j in range(self.state.size):
                if self.state.puzzle[i][j] != (count % (self.state.size * self.state.size)):
                    result += 1
                count += 1
        return result

    def manhattanDistance(self):
        # Taşların hedef konumlarına Manhattan uzaklığı toplamını hesaplar
        result = 0
        for i in range(self.state.size):
            for j in range(self.state.size):
                value = self.state.puzzle[i][j]
                if value == 0:
                    continue
                target_x = (value - 1) // self.state.size
                target_y = (value - 1) % self.state.size
                result += abs(i - target_x) + abs(j - target_y)
        return result

    def __str__(self):
        # Düğümün hamle dizisini döner
        return str(self.moves)

    def __lt__(self, other):
        # PriorityQueue için karşılaştırma yapılır
        return self.moves < other.moves
