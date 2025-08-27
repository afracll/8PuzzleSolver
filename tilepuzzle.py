import puzzle
import searches

def is_solvable(puzzle_str):
    # Puzzle dizisini sayılara çevir (0 hariç)
    puzzle_list = [int(n) for n in puzzle_str.split() if int(n) != 0]
    inversions = 0
    # Terslik sayısını hesapla
    for i in range(len(puzzle_list)):
        for j in range(i + 1, len(puzzle_list)):
            if puzzle_list[i] > puzzle_list[j]:
                inversions += 1
    # Çözülebilirlik kontrolü (terslik sayısı çift olmalı)
    return inversions % 2 == 0

def print_solution(title, search_result, initial_string):
    # Eğer search_result bir dict ise (yeni versiyon)
    if isinstance(search_result, dict):
        result = search_result['result']
        
        # Performance metrics yazdırılır
        print(f"\n{title} Performans Metrikleri:")
        print(f"  • Genişletilen düğüm sayısı: {search_result['nodes_expanded']}")
        print(f"  • Kuyruğa eklenen düğüm sayısı: {search_result['nodes_enqueued']}")
        print(f"  • Maksimum frontier boyutu: {search_result['max_frontier_size']}")
        print(f"  • Çalışma süresi: {search_result['execution_time']:.6f} saniye")
    else:
        # Eski versiyon - direkt Node nesnesi
        result = search_result
        print(f"\n{title} sonucu:")
    
    # Çözüm bulunamadıysa yazdır ve çık
    if result is None:
        print(f"  • Sonuç: Çözüm bulunamadı\n")
        return None

    # Çözüm bulunduysa çözüm yolu ve adımlar yazdırılır
    print(f"  • Sonuç: Çözüm bulundu! Hamle dizisi: {result.moves}")
    print(f"  • Çözüm uzunluğu: {len(result.moves)} hamle")
    
    t = puzzle.TilePuzzle(3)
    t.readPuzzle(initial_string)

    print(f"\n{title} Çözüm Adımları:")
    print("Adım 0:")
    t.printPuzzle()

    step = 1
    for m in result.moves:
        t.doMove(m)
        print(f"\nAdım {step} (Hamle: {m}):")
        t.printPuzzle()
        step += 1
    
    return search_result

def print_comparison(bfs_result, astar_result):
    # Her iki sonuç da dictionary olmalı ve çözüm bulunmuş olmalı
    if (isinstance(bfs_result, dict) and isinstance(astar_result, dict) and 
        bfs_result.get('result') and astar_result.get('result')):
        
        print("\n" + "="*50)
        print("PERFORMANS KARŞILAŞTIRMASI")
        print("="*50)
        print(f"{'Metrik':<25} {'BFS':<15} {'A*':<15} {'A* Avantajı'}")
        print("-" * 70)
        
        # Genişletilen düğümler
        bfs_expanded = bfs_result['nodes_expanded']
        astar_expanded = astar_result['nodes_expanded']
        expansion_ratio = bfs_expanded / astar_expanded if astar_expanded > 0 else float('inf')
        print(f"{'Genişletilen düğüm':<25} {bfs_expanded:<15} {astar_expanded:<15} {expansion_ratio:.2f}x daha az")
        
        # Kuyruğa eklenen düğümler
        bfs_enqueued = bfs_result['nodes_enqueued']
        astar_enqueued = astar_result['nodes_enqueued']
        enqueue_ratio = bfs_enqueued / astar_enqueued if astar_enqueued > 0 else float('inf')
        print(f"{'Kuyruğa eklenen düğüm':<25} {bfs_enqueued:<15} {astar_enqueued:<15} {enqueue_ratio:.2f}x daha az")
        
        # Maksimum frontier boyutu
        bfs_frontier = bfs_result['max_frontier_size']
        astar_frontier = astar_result['max_frontier_size']
        frontier_ratio = bfs_frontier / astar_frontier if astar_frontier > 0 else float('inf')
        print(f"{'Max frontier boyutu':<25} {bfs_frontier:<15} {astar_frontier:<15} {frontier_ratio:.2f}x daha küçük")
        
        # Çalışma süresi
        bfs_time = bfs_result['execution_time']
        astar_time = astar_result['execution_time']
        time_ratio = bfs_time / astar_time if astar_time > 0 else float('inf')
        print(f"{'Çalışma süresi (sn)':<25} {bfs_time:.6f}{'':>9} {astar_time:.6f}{'':>9} {time_ratio:.2f}x daha hızlı")
        
        # Çözüm uzunluğu
        bfs_moves = len(bfs_result['result'].moves)
        astar_moves = len(astar_result['result'].moves)
        print(f"{'Çözüm uzunluğu':<25} {bfs_moves:<15} {astar_moves:<15} {'Optimal' if bfs_moves == astar_moves else 'BFS optimal'}")
        
        print("\nSonuç: A* algoritması heuristik kullanarak arama uzayını daha verimli")
        print("       keşfeder ve genellikle daha az düğüm genişleterek çözüm bulur.")

# Test edilecek başlangıç durumları
baslangic_durumlari = [
    "1 2 3 4 5 6 0 7 8",
    "1 2 3 0 4 6 7 5 8", 
    "1 2 0 3 4 6 7 5 8",
]

print("TILE PUZZLE SOLVER - BFS vs A* PERFORMANS KARŞILAŞTIRMASI")
print("=" * 80)

# Her bir başlangıç durumu için BFS ve A* çözüm algoritmaları çalıştırılır
for i, initial in enumerate(baslangic_durumlari):
    print(f"\n--- Başlangıç Durumu {i+1} ---")
    t = puzzle.TilePuzzle(3)
    t.readPuzzle(initial)
    print("Başlangıç durumu:")
    t.printPuzzle()

    if not is_solvable(initial):
        print("⚠️  Bu başlangıç durumu çözülemez.")
        continue

    print("\n🔍 BFS ile çözüm aranıyor...")
    bfs_searcher = searches.Search(puzzle.TilePuzzle(3))
    bfs_searcher.start.state.readPuzzle(initial)
    bfs_result = bfs_searcher.bestFirst()
    print_solution("BFS", bfs_result, initial)

    print("\n🎯 A* (Manhattan Distance) ile çözüm aranıyor...")
    astar_searcher = searches.Search(puzzle.TilePuzzle(3))
    astar_searcher.start.state.readPuzzle(initial)
    astar_result = astar_searcher.aSearch(1)  # 1 = Manhattan distance
    print_solution("A*", astar_result, initial)
    
    # Karşılaştırma yazdır
    print_comparison(bfs_result, astar_result)
    
    if i < len(baslangic_durumlari) - 1:
        print("\n" + "="*80)

print("\n" + "="*80)
print("GENEL SONUÇLAR:")
print("• BFS (Breadth-First Search): Tüm düğümleri seviye seviye keşfeder")
print("• A*: Heuristik fonksiyon ile hedefe yönelik akıllı arama yapar") 
print("• A* genellikle daha az düğüm genişletir ve daha hızlı çözüm bulur")
print("• Her iki algoritma da optimal çözüm garantisi verir")
print("="*80)