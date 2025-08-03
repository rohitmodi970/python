# import playsound
q1 = "A queue follows _________: \nA.  LIFO principle.\t B. FIFO principle. \nC. Linear treed. \tD. Ordered array "
q2 = "The time complexity used for inserting a node in a priority queue on the basis of key is: \nA. O(n) \t B. O(n2)\nC. O(nlogn) \tD.  O(logn)"
q3 = "Which data structure do we use for testing a palindrome ?\nA. Heap \t B. Tree \nC.  Priority queue \t D. Stack"
q4 = "The tango tree is a type of: \nA. Binary Search Tree \tB. K-ary Tree \nC. Ternary Tree \tD. AVL Tree"
q5 = "Quick sort is also known as _______ .\nA. merge sort \tB. tree sort \nC.  shell sort \tD. partition and exchange sort"
q6 = "The total number of comparisons in a bubble sort is ________ .\nA. O(n logn) \tB. O(2n)\nC. O(n2)\tD. O(n)"
q7 = "New nodes are added to the ...... of the queue \nA. Front \tB. Back \nC. Middle \tD. Both A and B"
q8 = "The term push and pop is related to...... \nA. Array \tB.  Lists \nC. Stacks \tD. Trees"
q9 = "The situation when in a linked list START=NULL is ______ .\nA.  Underflow \tB.  Overflow \nC. Houseful \tD. Saturated"
q10 = "Which of the following is non-liner data structure?\nA. Stacks \tB. List \n C. Strings \tD. Trees"
question = (q1,q2,q3,q4,q5,q6,q7,q8,q9,q10)

a1 = "B"
a2="A"
a3="D"
a4="A"
a5 = "D"
a6 = "A"  
a7= "B"
a8 = "C"
a9 = "A"
a10 = "D"
answers = (a1,a2,a3,a4,a5,a6,a7,a8,a9,a10)
prize = (10000,30000,45000,90000,100000,125000,150000,250000,300000,500000)
def kaunbc():
     name = input("Enter your name : ")
     age = input("Enter your age: ")
     sum=0
     from playsound import playsound
     kbc = "Welcome To KBC"
     print(kbc.center(50))
     playsound("D:\\PYTHON\\Kaun Banega Crorepati - Kbc Intro Sound.mp3")
     print(name,"Let's Start KBC Game")
     
     playsound("D:\\PYTHON\\Kbc ! Question ! Sound Effect ! Notification.mp3")
     for i in range(0,10):
          print(i,"question worth of Rs",prize[i])
          print(question[i])
          playsound("D:\\PYTHON\\Kbc Clock.mp3")
          ans = input("Enter Option: ")
          playsound("D:\\PYTHON\\Kbc suspense Amitabh Bacchan.mp3")
          if(ans == answers[i]):
               print("Correct answer")
               sum= sum+prize[i]
               print("\nYou WIN Rs",sum)
               if(i==9):
                    print("\nYou WIN Rs",sum)
                    print("WINNER")
                    playsound("D:\\PYTHON\\7 Crore - Kaun Banega Crorepati.mp3")
          else:
               print("Wrong answer")
               playsound("D:\\PYTHON\\Kbc - Wrong Answer Sound.mp3")
               print("Total Win Rs",sum)
               playsound("D:\\PYTHON\\KBC - Audience Clapping.mp3")
               return 
          
kaunbc()