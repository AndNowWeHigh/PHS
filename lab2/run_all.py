from test_naive_map_1 import main_1
from test_pessimistic_2 import main_2
from test_optimistic_3 import main_3
from test_iatomiclong_4 import main_4

def main():
    print("=== Naive Map ===", flush=True)
    main_1()

    print("\n=== Locked Map ===", flush=True)
    main_2()

    print("\n=== Optimistic Map ===", flush=True)
    main_3()

    print("\n=== IAtomicLong ===", flush=True)
    main_4()

if __name__ == "__main__":
    main()