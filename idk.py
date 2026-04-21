import random

def random_numbers(count, low=0, high=100):
    return [random.randint(low, high) for _ in range(count)]

def bubble_sort(numbers):
    n = len(numbers)
    for i in range(n):
        for j in range(0, n - i - 1):
            if numbers[j] > numbers[j+1]:
                numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
    return numbers

def main():
    test_list = [5, 1, 4, 2, 8]
    print("bubble_sort:", bubble_sort(test_list))

    nums = random_numbers(10)
    idk = bubble_sort(nums)
    print(idk)

if __name__ == "__main__":
    main()