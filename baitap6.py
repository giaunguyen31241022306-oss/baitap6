import itertools
import random

# Khai báo một list ở mức global
list1= []
# Tạo một mảng ngẫu nhiên 100 phần tử chứa giá trị từ 1 đến 100
for i in range(10):
    list1.append(random.randint(1,100))

def print_list():
    '''In ra danh sách các phần tử trong mảng'''
    for item in list1:
        print(item, end=',')

def ex_01():
    '''Write a Python program to sum all the items in a list.'''
    sum= 0
    for item in list1:
        sum += item
    print(f"Sum all items in list: {sum}")

def ex_02():
    '''
    Write a Python program to multiply all the items in a list.
    :return:
    '''
    mul= 1
    for item in list1:
        mul *= item
    print(f"Multiply all the items in a list: {mul}")

def ex_03():
    '''3. Write a Python program to get the largest number from a list.'''
    biggest= list1[0]
    for item in list1:
        if item > biggest:
            biggest= item
    print(f"The largest number is: {biggest}")

def ex_04():
    '''Write a Python program to get the smallest number from a list.'''
    smallest= list1[0]
    for item in list1:
        if item < smallest:
            smallest = item
    print(f"The smallest is: {smallest}")

def ex_05():
    '''Write a Python program to count the number of strings from a given list of strings. The string length is 2 or more and the first and last characters are the same.'''
    s= input("Nhập chuỗi: ").split()
    count= 0
    for item in s:
        if len(item)>=2 and item[0]==item[-1]:
            count+=1
        print("The number of strings from a given list of string:", count)

def ex_06():
    '''Write a Python program to get a list, sorted in increasing order by the last
# element in each tuple from a given list of non-empty tuples.'''
    lst6= [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
    print("List ban đầu: ", lst6)
    sorted_list= sorted(lst6, key=lambda x: x[-1])
    print("List sau khi sắp xếp", sorted_list)

def ex_07():
    '''Write a Python program to remove duplicates from a list.'''
    lst7 = [1, 2, 2, 3, 4, 4, 5]
    print("Original list:", lst7)
    no_duplicates = list(set(lst7))
    print(no_duplicates)
    result7 = []
    for item in lst7:
        if item not in result7:
            result7.append(item)
    print("List after removing duplicates (keep order):", result7)

def ex_08():
    '''Write a Python program to check if a list is empty or not.'''
    lst8= input("Nhập các phần tử (cách nhau bởi dấu cách): ").split()
    if lst8 == []:
        print("List is empty")
    else:
        print("List is not empty")

def ex_09():
    '''Write a Python program to clone or copy a list.'''
    lst9= [1,3,5,4,7]
    print("Original list:", lst9)
    copy_lst9= lst9[:]
    print("Copy list:", copy_lst9)

def ex_10():
    '''Write a Python program to find words longer than n from a given list of words.'''
    s10= input("Nhập list: ").split()
    num10= int(input("Nhập số n: "))
    lst10= [w for w in s10 if len(w) > num10]
    print("Từ dài hơn là: ",num10, ":", lst10)

def ex_11():
    '''Write a Python function that takes two lists and returns True if they have at least one common member.'''
    lst11 = input("Nhập list 1: ").split()
    lst12 = input("Nhập list 2: ").split()

    result11 = any(x in lst12 for x in lst11)
    print(result11)

def ex_12():
    '''Write a Python program to print a specified list after removing the 0th, 4th and 5th elements.'''

    lst13 = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
    print("Original list:", lst13)

    result12 = [x for i, x in enumerate(lst13) if i not in (0, 4, 5)]
    print("After removing 0th, 4th, 5th:", result12)


def ex_13():
    '''Write a Python program to generate a 3*4*6 3D array whose each element is *.'''

    array = [[['*' for _ in range(6)] for _ in range(4)] for _ in range(3)]
    print("3D array:")
    print(array)


def ex_14():
    '''Write a Python program to print the numbers of a specified list after removing even numbers from it.'''

    lst14 = list(map(int, input("Nhập list: ").split()))
    result14 = [x for x in lst14 if x % 2 != 0]
    print("After removing even numbers:", result14)


def ex_15():
    '''Write a Python program to shuffle and print a specified list.'''

    lst15 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("Original list:", lst15)
    random.shuffle(lst15)
    print("Shuffled list:", lst15)


def ex_16():
    '''Generate and print a list of the first and last 5 square numbers between 1 and 30 (inclusive).'''

    squares16 = [i * i for i in range(1, 31) if i * i <= 30]
    print("All square numbers (1–30):", squares16)

    # Lấy 5 số đầu và 5 số cuối
    result16 = squares16[:5] + squares16[-5:]
    print("First 5 and last 5:", result16)


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def ex_17():
    '''Check if all numbers in a list are prime.'''

    nums17 = list(map(int, input("Nhập list: ").split()))

    result17 = all(is_prime(n) for n in nums17)
    print("All numbers are prime?", result17)


def ex_18():
    '''Generate all permutations of a list.'''
    lst18 = [1, 2, 3]
    perms18 = list(itertools.permutations(lst18))
    print("All permutations:", perms18)


def ex_19():
    '''Calculate the difference between two lists.'''
    lst19 = [1, 2, 3, 4]
    lst20 = [2, 4, 6]
    diff19 = list(set(lst19) - set(lst20))
    print("Difference (lst19 - lst20):", diff19)


def ex_20():
    '''Access the index of a list.'''
    lst21 = ['a', 'b', 'c', 'd']
    for i, val20 in enumerate(lst21):
        print("Index:", i, "Value:", val20)


def ex_21():
    '''Convert a list of characters into a string.'''
    chars21 = ['P', 'y', 't', 'h', 'o', 'n']
    result21 = ''.join(chars21)
    print("String:", result21)


def ex_22():
    '''Find the index of an item in a list.'''
    lst22 = ['red', 'green', 'blue']
    item22 = 'green'
    print("Index of", item22, ":", lst22.index(item22))


def ex_23():
    '''Flatten a shallow list.'''
    shallow23 = [[1, 2], [3, 4], [5, 6]]
    flat23 = [x for sub in shallow23 for x in sub]
    print("Flattened list:", flat23)


def ex_24():
    '''Append a list to the second list.'''
    lst24 = [1, 2, 3]
    lst25 = [4, 5, 6]
    lst25.extend(lst24)
    print("After appending:", lst25)


def ex_25():
    '''Select a random item from a list.'''
    lst_25 = [10, 20, 30, 40, 50]
    print("Random choice:", random.choice(lst_25))


def ex_26():
    '''Check if two lists are circularly identical.'''
    lst26_1 = [1, 2, 3, 4]
    lst26_2 = [3, 4, 1, 2]
    result26 = ' '.join(map(str, lst26_2)) in ' '.join(map(str, lst26_1 * 2))
    print("Circularly identical?", result26)


def ex_27():
    '''Find the second smallest number in a list.'''
    lst27 = [5, 1, 8, 2, 9]
    uniq27 = sorted(set(lst27))
    print("Second smallest:", uniq27[1])


def ex_28():
    '''Find the second largest number in a list.'''
    lst28 = [5, 1, 8, 2, 9]
    uniq28 = sorted(set(lst28), reverse=True)
    print("Second largest:", uniq28[1])


def ex_29():
    '''Get unique values from a list.'''
    lst29 = [1, 2, 2, 3, 4, 4, 5]
    unique29 = list(set(lst29))
    print("Unique values:", unique29)


from collections import Counter

def ex_30():
    '''Get the frequency of elements in a list.'''
    lst30 = [1, 2, 2, 3, 4, 4, 5, 5, 5]
    freq30 = Counter(lst30)
    print("Frequency of elements:", freq30)

def ex_31():
    '''Count elements in a list within a specified range.'''
    lst31 = [10, 20, 30, 40, 50, 60]
    count31 = sum(1 for x31 in lst31 if 20 <= x31 <= 50)
    print("Count:", count31)


def ex_32():
    '''Check whether a list contains a sublist.'''
    lst32 = [1, 2, 3, 4, 5]
    sub32 = [2, 3]
    result32 = any(lst32[i32:i32+len(sub32)] == sub32 for i32 in range(len(lst32)-len(sub32)+1))
    print("Contains sublist?", result32)


def ex_33():
    '''Generate all sublists of a list.'''
    lst33 = [1, 2, 3]
    sublists33 = [lst33[i33:j33] for i33 in range(len(lst33)) for j33 in range(i33+1, len(lst33)+1)]
    print("Sublists:", sublists33)


def ex_34():
    '''Sieve of Eratosthenes to compute primes up to n.'''
    n34 = 30
    sieve34 = [True] * (n34+1)
    primes34 = []
    for p34 in range(2, n34+1):
        if sieve34[p34]:
            primes34.append(p34)
            for i34 in range(p34*p34, n34+1, p34):
                sieve34[i34] = False
    print("Primes up to", n34, ":", primes34)


def ex_35():
    '''Concatenate list with range 1 to n.'''
    lst35 = ['p', 'q']
    n35 = 5
    result35 = [x35+str(i35) for i35 in range(1, n35+1) for x35 in lst35]
    print("Concatenated list:", result35)


def ex_36():
    '''Get variable ID'''
    x36 = "Python"
    print("ID:", id(x36))


def ex_37():
    '''Find common items in two lists'''
    lst37a = [1, 2, 3, 4]
    lst37b = [3, 4, 5, 6]
    common37 = list(set(lst37a) & set(lst37b))
    print("Common items:", common37)


def ex_38():
    '''Swap every n-th value with (n+1)-th'''
    lst38 = [0, 1, 2, 3, 4, 5]
    for i38 in range(0, len(lst38)-1, 2):
        lst38[i38], lst38[i38+1] = lst38[i38+1], lst38[i38]
    print("Swapped list:", lst38)


def ex_39():
    '''Convert list of integers to single integer'''
    lst39 = [11, 33, 50]
    num39 = int(''.join(map(str, lst39)))
    print("Single integer:", num39)


def ex_40():
    '''Split list based on first character'''
    lst40 = ["apple", "banana", "apricot", "cherry", "blueberry"]
    result40 = {}
    for w40 in lst40:
        key40 = w40[0]
        result40.setdefault(key40, []).append(w40)
    print("Split by first char:", result40)


def ex_41():
    '''Create multiple lists'''
    lst41a, lst41b, lst41c = [], [], []
    for i41 in range(3):
        lst41a.append(i41)
        lst41b.append(i41*2)
        lst41c.append(i41*3)
    print(lst41a, lst41b, lst41c)


def ex_42():
    '''Find missing and additional values in two lists'''
    lst42a = ['a','b','c','d','e','f']
    lst42b = ['d','e','f','g','h']
    missing42 = set(lst42a) - set(lst42b)
    additional42 = set(lst42b) - set(lst42a)
    print("Missing:", missing42)
    print("Additional:", additional42)


def ex_43():
    '''Split list into different variables'''
    lst43 = [1, 2, 3]
    a43, b43, c43 = lst43
    print(a43, b43, c43)


def ex_44():
    '''Generate groups of five consecutive numbers'''
    result44 = [[i44+j44 for j44 in range(5)] for i44 in range(0, 25, 5)]
    print("Groups:", result44)


def ex_45():
    '''Convert pair of values into sorted unique array'''
    pair45 = [(1, 2), (3, 4), (1, 2), (5, 6)]
    result45 = sorted(set(sum(pair45, ())))
    print("Sorted unique array:", result45)


def ex_46():
    '''Select odd items from a list'''
    lst46 = [1, 2, 3, 4, 5, 6, 7]
    result46 = [x46 for i46, x46 in enumerate(lst46) if i46 % 2 == 1]
    print("Odd items:", result46)


def ex_47():
    '''Insert an element before each element of a list'''
    lst47 = [1, 2, 3]
    elem47 = 0
    result47 = []
    for x47 in lst47:
        result47.append(elem47)
        result47.append(x47)
    print("Inserted list:", result47)


def ex_48():
    '''Print nested lists each on a new line'''
    lst48 = [[1, 2], [3, 4], [5, 6]]
    for sub48 in lst48:
        print(sub48)


def ex_49():
    '''Convert list to list of dictionaries'''
    colors49 = ["Black", "Red", "Maroon", "Yellow"]
    codes49 = ["#000000", "#FF0000", "#800000", "#FFFF00"]
    result49 = [{"color_name": c49, "color_code": code49} for c49, code49 in zip(colors49, codes49)]
    print(result49)


def ex_50():
    '''Sort a list of nested dictionaries'''
    lst50 = [{"name": "John", "age": 25}, {"name": "Jane", "age": 20}, {"name": "Tom", "age": 30}]
    result50 = sorted(lst50, key=lambda x50: x50["age"])
    print(result50)


def ex_51():
    '''Split a list every Nth element'''
    lst51 = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n']
    N51 = 3
    result51 = [lst51[i51::N51] for i51 in range(N51)]
    print(result51)

if __name__== '__main__':
    print_list()
    ex_01()
    ex_02()
    ex_03()
    ex_04()
    ex_05()
    ex_06()
    ex_07()
    ex_08()
    ex_09()
    ex_10()
    ex_11()
    ex_12()
    ex_13()
    ex_14()
    ex_15()
    ex_16()
    ex_17()
    ex_18()
    ex_19()
    ex_20()
    ex_21()
    ex_22()
    ex_23()
    ex_24()
    ex_25()
    ex_26()
    ex_27()
    ex_28()
    ex_29()
    ex_30()
    ex_31()
    ex_32()
    ex_33()
    ex_34()
    ex_35()
    ex_36()
    ex_37()
    ex_38()
    ex_39()
    ex_40()
    ex_41()
    ex_42()
    ex_43()
    ex_44()
    ex_45()
    ex_46()
    ex_47()
    ex_48()
    ex_49()
    ex_50()
    ex_51()




