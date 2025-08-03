# print("Hello world",7)
# print(5)
# print("Bye")
# print(13*5)

# if __name__ == '__main__':
#     result = []
#     for _ in range(int(input("hello"))):
#         name = input("Enter name: ")
#         score = float(input("Enter score: "))
#         result.append([name,score])
#     student_dict = dict(result)
#     values = student_dict.values()
#     min_values =  min(values)
#     second_dict  = {k:v for k, v in student_dict.items() if v != min_values}
    
#     lst = sorted([k for k,v in second_dict.items() if v == min(second_dict.values())])
    # print(result)
    # for i in lst:
    #     print(i)
# if __name__ == '__main__':
#      n = int(input("hello: "))
#      student_marks = {}
#      for _ in range(n):
#          name, *line = input("name: ").split()
#          scores = list(map(float, line))
#          student_marks[name] = scores
#         # print(scores)
    
#      query_name = input()
#      if query_name in student_marks:
#           avg = sum(student_marks[query_name])/len(student_marks[query_name])
#           print(avg.2f)
    #  print(values)
if __name__ == '__main__':
    n = int(input("hello : "))
    arr = set(map(int, input("score: " ).split()))
    print(sorted(arr[-2]))
    
