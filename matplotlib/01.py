from matplotlib  import pyplot as pyp

x = [1,3,5,7,9,11]
y = [14,8,10,12,4,2]

# pyp.plot(x,y)
# pyp.title = 'Graph'
# pyp.bar(x,y)
# pyp.hist(y)
x2 =3*x
y2 = 3*y
pyp.pie(y,labels = x)
pyp.xlabel("X-axis")
pyp.ylabel("y-axis")
pyp.title("Graph")
pyp.show()
# # importing libraries
# import matplotlib.pyplot as plt
# import numpy as np

# # generating two series of random 
# # values using numpy random module 
# # of shape (500,1)
# series1 = np.random.randn(400, 1)
# series2 = np.random.randn(400, 1)

# # plotting first histogram
# plt.hist(series1)

# # plotting second histogram
# plt.hist(series2)


# # Showing the plot using plt.show()
# plt.show()
