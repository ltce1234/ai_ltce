# Experiment No :- 05

def findLocalMaxima(n, arr):
    mx = []

    # Check the first element
    if arr[0] > arr[1]:
        mx.append(0)

    # Check for local maxima in the middle of the array
    for i in range(1, n - 1):
        if arr[i - 1] < arr[i] > arr[i + 1]:
            mx.append(i)

    # Check the last element
    if arr[n - 1] > arr[n - 2]:
        mx.append(n - 1)

    # Print the points of local maxima
    if len(mx) > 0:
        print("Points of Local Maxima are:", end=' ')
        print(*mx)
    else:
        print("There are no points of Local maxima.")


# Main block
if __name__ == '__main__':
    n = 9
    arr = [10, 10, 15, 14, 13, 25, 5, 4, 3]
    findLocalMaxima(n, arr)
