import fastloop
import time

def py_liner_mul(a, b, ran):
    res = 0
    for i in range(ran):
        res += a * b * i
    return res

def count_down(s, text):
    for i in range(s):
        print("\r%s  %d"%(text, s - i), end = "", flush = True)
        time.sleep(1)

print("\n\nWelcome !,\nThe Race Between Sound and Light !!\nfirst, you must fill the following :\n\nNOTE : it's nice to gave 'range' a value of 10000000 ,\njust to notice the deffrent\n", flush = True)
    

print("\npy_liner_mul(a, b, range) -> int {python copy}", flush = True)

while True:
    try:
        py_a = int(input("enter 'a' value for python : "))
        break
    except ValueError:
        print("must be a number", flush = True)
        continue
while True:
    try:
        py_b = int(input("enter 'b' value for python : "))
        break
    except ValueError:
        print("must be a number", flush = True)
        continue
while True:
    try:
        py_ran = int(input("enter 'range' value for python : "))
        break
    except ValueError:
        print("must be a number", flush = True)
        continue

print("\n liner_mul(a, b, range) -> int {pybind11 + C++}", flush = True)
while True:
    try:
        cpp_a = int(input("enter 'a' value for C++ : "))
        break
    except ValueError:
        print("must be a number", flush = True)
        continue
while True:
    try:
        cpp_b = int(input("enter 'b' value for C++ : "))
        break
    except ValueError:
        print("must be a number", flush = True)
        continue
while True:
    try:
        cpp_ran = int(input("enter 'range' value for C++ : "))
        break
    except ValueError:
        print("must be a number", flush = True)
        continue

print("\n\nlet's dive in !!", flush = True)

py_start = time.time()
print("python start computing ....\n\n", flush = True)
py_res = py_liner_mul(py_a, py_b, py_ran)
py_end = time.time() - py_start
print(py_res, flush = True)
print("python end at %f\n\n\n"%py_end, flush = True)

count_down(3, "{just counting down} repare for the shuck in : ")

cpp_start = time.time()
print("\n\n\n\nC++ launch with bind of pybind11 inside python !!!!\n\n", flush = True)
cpp_res = fastloop.liner_mul(cpp_a, cpp_b, cpp_ran)
cpp_end = time.time() - cpp_start
print(cpp_res, flush = True)
print("\n\nC++ end at %f !!!\n\n\n"%cpp_end, flush = True)
print("python result : %d\nC++ resualt : %d\n\npython time : %f\nC++ time : %f"%(py_res, cpp_res, py_end, cpp_end), flush = True)
print("\nsorry for chuck you down :)\n\n\n", flush = True)
