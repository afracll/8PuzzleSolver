from random import randint

class TilePuzzle:
    def __init__(self, size):
        # Puzzle boyutu 
        self.size = size
        # Puzzle tahtası
        self.puzzle = []
        # Boş karenin (0) konumu
        self.zero = (0, 0)
        # Yapılabilecek hareketler
        self.moves = ["U", "D", "L", "R"]

        # Başlangıçta çözülmüş puzzle oluşturulur
        count = 1
        for i in range(size):
            self.puzzle.append([])
            for j in range(size):
                self.puzzle[i].append(count)
                count += 1
        self.puzzle[size - 1][size - 1] = 0
        self.zero = (size - 1, size - 1)

    def readPuzzle(self, string):
        # String halindeki puzzle verisini matris formatına çevirir
        a = string.split(" ")
        count = 0
        for i in range(self.size):
            for j in range(self.size):
                if int(a[count]) == 0:
                    self.zero = (i, j)
                self.puzzle[i][j] = int(a[count])
                count += 1

    def checkPuzzle(self):
        # Puzzle hedef durumda mı kontrol eder
        count = 1
        for i in range(self.size):
            for j in range(self.size):
                if self.puzzle[i][j] != (count % (self.size * self.size)):
                    return False
                count += 1
        return True

    def swap(self, coord1, coord2):
        # İki kareyi yer değiştirir
        x1, y1 = coord1
        x2, y2 = coord2
        temp = self.puzzle[x1][y1]
        self.puzzle[x1][y1] = self.puzzle[x2][y2]
        self.puzzle[x2][y2] = temp

    def up(self):
        # Yukarı hareket
        if self.zero[0] != 0:
            self.swap((self.zero[0] - 1, self.zero[1]), self.zero)
            self.zero = (self.zero[0] - 1, self.zero[1])

    def down(self):
        # Aşağı hareket
        if self.zero[0] != self.size - 1:
            self.swap((self.zero[0] + 1, self.zero[1]), self.zero)
            self.zero = (self.zero[0] + 1, self.zero[1])

    def left(self):
        # Sola hareket
        if self.zero[1] != 0:
            self.swap((self.zero[0], self.zero[1] - 1), self.zero)
            self.zero = (self.zero[0], self.zero[1] - 1)

    def right(self):
        # Sağa hareket
        if self.zero[1] != self.size - 1:
            self.swap((self.zero[0], self.zero[1] + 1), self.zero)
            self.zero = (self.zero[0], self.zero[1] + 1)

    def printPuzzle(self):
        # Puzzle'ı ekrana yazdırır
        for i in range(self.size):
            for j in range(self.size):
                print(self.puzzle[i][j], end=" ")
            print()

    def doMove(self, move):
        # Belirtilen hamleyi uygular
        if move == "U":
            self.up()
        if move == "D":
            self.down()
        if move == "L":
            self.left()
        if move == "R":
            self.right()

    def permute(self, numPerm):
        # Belirli sayıda rastgele hamle uygular (karıştırma için)
        for i in range(numPerm):
            self.doMove(self.moves[randint(0, 3)])

    def parseMoveSequence(self, string):
        # Verilen hamle dizisini sırayla uygular
        for m in string:
            self.doMove(m)
