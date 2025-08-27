import puzzle
import sys
import math

# Komut satırından gelen ilk argüman: puzzle dizgesi
puzzleString = sys.argv[1]

# Puzzle dizgesi boşluklara ayrılarak liste haline getirilir
puzzleArray = puzzleString.split(" ")

# Puzzle boyutu hesaplanır ve TilePuzzle nesnesi oluşturulur
p = puzzle.TilePuzzle(int(math.sqrt(len(puzzleArray))))

# Puzzle verisi string olarak yüklenir
p.readPuzzle(puzzleString)

# Komut satırından gelen ikinci argüman: hareket dizisi uygulanır
p.parseMoveSequence(sys.argv[2])

# Puzzle çözüldü mü kontrol edilir ve sonuç yazdırılır
print(p.checkPuzzle())
