def merge(left, right):
    result = []
    i = j = 0
    
    # Compare both halves and append smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    # Append any remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Recursive merge sort implementation
def sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = sort(arr[:mid])
    right = sort(arr[mid:])
    
    # Merge the sorted halves
    return merge(left, right)


# Sort the elements and find median
def sortAndFindMedian(numbers):
    sorted_array = sort(numbers)
    print("Sorted Array: ", sorted_array)
    n = len(sorted_array)
    return (sorted_array[n//2 -1] + sorted_array[n//2])/2 if(n % 2 == 0) else sorted_array[n//2]



user_input =  input("Enter numbers separated by space: ").strip()

if not user_input:
    print("No numbers entered. Enter numbers to sort and find median")
    exit()

try: 
    input_array = list(map(int, user_input.split()))
    
except ValueError:
    print("Error - Please enter only numbers separated by space")
    exit()
    

print("Input Array: ", input_array)
median = sortAndFindMedian(input_array)
print("Median:", median)

