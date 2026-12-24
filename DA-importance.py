
Data Analysis is the process of inspecting,cleaning,transforming and modeling data to discover useful insights,support decision-making and identity patterns.

--> Descriptive Analysis --> Summarizing data (Avg Sales per month) --> Diagnostic Analysis --> Understanding causes (Why sales dropped) --> Predictive Analysis (Forecasting future outcomes) (Predicting Customer Rentition) --> Prescriptive Analysis --> Suggesting actions based on data (Eg: Best Marketing Stratagies).

Numpy --> Numerical Python --> Provides support for multi-dimensional arrays,mathematical functions,linear algebra functions.(Faster Computation,Memory efficient,vectorized operations)

Financial Analysis,Machine Learning,Image processing.

!pip install numpy


!pip install numpy
     
Requirement already satisfied: numpy in /usr/local/lib/python3.13/dist-packages (2.4.6)

#Creating Numpy arrays
import numpy as np
     

#1-D array
arr1 = np.array([1,2,3,4])
print(arr1)
print(type(arr1))
print(arr1.ndim)
     
[1 2 3 4]
<class 'numpy.ndarray'>
1

#2D array
arr2 = np.array([[1,2,3],[4,5,6]])
print(arr2)
print(arr2.ndim) #dimension of the array
print(arr2.size) #number of elements
print(arr2.shape)
     
[[1 2 3]
 [4 5 6]]
2
6
(2, 3)

#Array of zeros
zeros = np.zeros(3)
print(zeros)
zeros = np.zeros((3,3))
print(zeros)
     
[0. 0. 0.]
[[0. 0. 0.]
 [0. 0. 0.]
 [0. 0. 0.]]

#Array of ones
ones = np.ones(3)
print(ones)
one = np.ones((3,3))
print(one)
     
[1. 1. 1.]
[[1. 1. 1.]
 [1. 1. 1.]
 [1. 1. 1.]]

#Identity matrix
identity = np.eye(4)
print(identity)
     
[[1. 0. 0. 0.]
 [0. 1. 0. 0.]
 [0. 0. 1. 0.]
 [0. 0. 0. 1.]]

#Generating Range of Numbers
range_arr = np.arange(1,10,2)
print(range_arr)
#Linearly spaced values
lin_space = np.linspace(0,10)
print(lin_space)
     
[1 3 5 7 9]
[ 0.          0.20408163  0.40816327  0.6122449   0.81632653  1.02040816
  1.2244898   1.42857143  1.63265306  1.83673469  2.04081633  2.24489796
  2.44897959  2.65306122  2.85714286  3.06122449  3.26530612  3.46938776
  3.67346939  3.87755102  4.08163265  4.28571429  4.48979592  4.69387755
  4.89795918  5.10204082  5.30612245  5.51020408  5.71428571  5.91836735
  6.12244898  6.32653061  6.53061224  6.73469388  6.93877551  7.14285714
  7.34693878  7.55102041  7.75510204  7.95918367  8.16326531  8.36734694
  8.57142857  8.7755102   8.97959184  9.18367347  9.3877551   9.59183673
  9.79591837 10.        ]

#Array indexing and slicing
import numpy as np
arr = np.array([10,20,40,50])
#print(arr.size)
#print(len(arr))
#print(arr[0])
#print(arr[-1])
#2-D array
arr = np.array([[1,4,5],[6,2,3],[8,-1,3]])
print(arr)
#AXIS-0 -->ROWS,AXIS-1 -->COLS
print(arr[0])
print(arr[-1])
print(arr[0][1:])
print(arr[-1][1:])
#to get column wise --> first we access row-wise
print(arr[0:,0])  #all rows,first column
print(arr[0:,-1])  #all rows,last column
print(arr[0:,1])
print(arr[1:,:2])
print(arr[0:2,1:])
print(arr[1:,1:])
     
[[ 1  4  5]
 [ 6  2  3]
 [ 8 -1  3]]
[1 4 5]
[ 8 -1  3]
[4 5]
[-1  3]
[1 6 8]
[5 3 3]
[ 4  2 -1]
[[ 6  2]
 [ 8 -1]]
[[4 5]
 [2 3]]
[[ 2  3]
 [-1  3]]

#Shaping,Reshaping and operations
arr = np.array([[3,4,2],[5,3,4]])
print(arr)
print(arr.shape)
#to reshape an array we use the concept of factors
reshaped = arr.reshape(6,1)
print(reshaped)
reshaped = arr.reshape(3,2)
print(reshaped)
#reshaped = arr.reshape(1,8) #valueerror we should check as per size
print(reshaped)
f = np.arange(12)
print(f)
#Transform 1D to 2D
n = f.reshape(2,6)
print(n)
k = f.reshape(3,4)
print(k)
     
[[3 4 2]
 [5 3 4]]
(2, 3)
[[3]
 [4]
 [2]
 [5]
 [3]
 [4]]
[[3 4]
 [2 5]
 [3 4]]
[[3 4]
 [2 5]
 [3 4]]
[ 0  1  2  3  4  5  6  7  8  9 10 11]
[[ 0  1  2  3  4  5]
 [ 6  7  8  9 10 11]]
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]

k = np.array([[1,4,2],[9,5,3]])
print(k)
l = k.T #returns the transpose of the matrix
print(l)
     
[[1 4 2]
 [9 5 3]]
[[1 9]
 [4 5]
 [2 3]]

print(l.flatten())  #convert to 1D
     
[1 9 4 5 2 3]

#Mathematical operations
a = np.array([[1,4,5],[7,8,9]])
b = np.array([[1,4,5],[7,8,9]])
#Element wise operations
print(a+2)
print(a-2)
print(a*2)
print(a**2)
#Basic aggregation functions
print(np.add(a,b))
print(np.subtract(a,b))
print(np.mean(a))
print(np.min(a))
print(np.max(a))
print(np.median([23,1,3,7,8]))  #sort and then median
     
[[ 3  6  7]
 [ 9 10 11]]
[[-1  2  3]
 [ 5  6  7]]
[[ 2  8 10]
 [14 16 18]]
[[ 1 16 25]
 [49 64 81]]
[[ 2  8 10]
 [14 16 18]]
[[0 0 0]
 [0 0 0]]
5.666666666666667
1
9
7.0

#Linear Algebra with Numpy
print(a.shape)
print(b.shape)
#matrix multiplication
#print(np.dot(a,b)) #ValueError as number of columns in first matrix is not matching with number of rows in second matrix
b = b.reshape(3,2)
print(a)
print(b)
print(np.dot(a,b))
print(np.linalg.det(np.array([[2,3],[4,5]])))  #To get determinant it should be a square array
     
(2, 3)
(3, 2)
[[1 4 5]
 [7 8 9]]
[[1 4]
 [5 7]
 [8 9]]
[[ 61  77]
 [119 165]]
-2.0
Pandas --> Powerful Data analytical package Data Manipulation and analysis library --> handles structured data like tables --> excel,csv --> Supports data cleaning,data transformations and aggregations.. !pip install pandas 1-D Series 2-D DataFrame


import pandas as pd
     

#Series --> One Dimensional labeled array
#Product prices
product_prices = pd.Series([2900,3500,4500])
#product_prices
product_prices = pd.Series([2900,3500,4500],index = ["Earbuds","Bluetooth Speakers","Smartwatch"])
print(product_prices)
print(product_prices.index)  #returns the index
print(product_prices.Earbuds)
print(type(product_prices))
print(type(product_prices.values))
     
Earbuds               2900
Bluetooth Speakers    3500
Smartwatch            4500
dtype: int64
Index(['Earbuds', 'Bluetooth Speakers', 'Smartwatch'], dtype='object')
2900
<class 'pandas.core.series.Series'>
<class 'numpy.ndarray'>

#DataFrame --> Two-Dimensional table with labeled rows and columns
data={
    "Products":["Wireless Earbuds","Smartphones","Laptops"],
    "Brand":["Noise","Realme","Asus"],
    "Price":[1000,20000,75000],
    "Stock":[5,10,20]
}
df = pd.DataFrame(data)
df
     
Products	Brand	Price	Stock
0	Wireless Earbuds	Noise	1000	5
1	Smartphones	Realme	20000	10
2	Laptops	Asus	75000	20

#Convert and read as csv files
df.to_csv("products.csv")
     

f = pd.read_csv("products.csv")
f
print(f.head())  #top 5 rows
print(f.tail())  #last 5 rows
     
   Unnamed: 0          Products   Brand  Price  Stock
0           0  Wireless Earbuds   Noise   1000      5
1           1       Smartphones  Realme  20000     10
2           2           Laptops    Asus  75000     20
   Unnamed: 0          Products   Brand  Price  Stock
0           0  Wireless Earbuds   Noise   1000      5
1           1       Smartphones  Realme  20000     10
2           2           Laptops    Asus  75000     20

#Loading the libraries
import numpy as np
import pandas as pd
     

#Load the dataset
df = pd.read_csv("/content/Products.csv")
df
     
Product	Brand	Price	Stock	BestSeller
0	Monitor	EchoBoom	43625	182	True
1	Bluetooth Speaker	SoundMax	10067	117	True
2	Laptop	SkyLink	65982	152	False
3	Webcam	EchoBoom	44852	115	False
4	Headphones	TechNova	53477	61	False
5	Webcam	SkyLink	48180	104	False
6	USB Cable	ByteCore	45096	63	False
7	Wireless Earbuds	ByteCore	45812	82	True
8	USB Cable	VoltX	77217	173	True
9	Hard Drive	SkyLink	65798	146	True
10	Laptop	NextGen	53616	24	False
11	Laptop	SoundMax	15764	116	True
12	SSD	NextGen	32934	81	False
13	Tablet	SoundMax	2826	42	True
14	Printer	PixelPro	79898	63	True
15	Router	EchoBoom	74190	127	True
16	Router	SkyLink	63027	66	True
17	Drone	SkyLink	21901	109	True
18	Projector	VoltX	72679	81	True
19	Webcam	VoltX	17138	83	False
20	Projector	TechNova	57509	73	False
21	Monitor	SkyLink	73788	52	True
22	Smartwatch	NovaTech	1559	192	False
23	Gaming Mouse	TimeTrack	2098	42	True
24	Headphones	TechNova	9591	20	False
25	Projector	PixelPro	54897	157	False
26	Power Bank	EchoBoom	8318	187	True
27	Smartphone	VoltX	63764	24	True
28	SSD	NovaTech	53013	25	False
29	Wireless Earbuds	PixelPro	39122	30	False
30	Webcam	NovaTech	63799	28	True
31	Laptop	PixelPro	26906	24	True
32	Gaming Mouse	TimeTrack	41963	101	False
33	Drone	SoundMax	3968	135	False
34	Smartphone	TimeTrack	35150	44	False
35	Bluetooth Speaker	TechNova	4649	56	False
36	Wireless Earbuds	NextGen	27632	56	False
37	Drone	SoundMax	23211	184	False
38	Tablet	NextGen	10142	77	True
39	Hard Drive	NextGen	72236	34	True
40	Hard Drive	SkyLink	8179	63	True
41	Microphone	ByteCore	48817	138	True
42	Projector	PixelPro	19005	136	False
43	Monitor	ByteCore	14169	145	False
44	Laptop	ByteCore	4447	70	True
45	Headphones	TechNova	64078	143	True
46	Smartphone	TimeTrack	46200	94	True
47	SSD	VoltX	1266	5	True
48	Printer	NextGen	17706	169	True
49	Smartphone	VoltX	63451	130	False

df.info()
     
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 50 entries, 0 to 49
Data columns (total 5 columns):
 #   Column      Non-Null Count  Dtype 
---  ------      --------------  ----- 
 0   Product     50 non-null     object
 1   Brand       50 non-null     object
 2   Price       50 non-null     int64 
 3   Stock       50 non-null     int64 
 4   BestSeller  50 non-null     bool  
dtypes: bool(1), int64(2), object(2)
memory usage: 1.7+ KB

df.describe()  #generate descriptive statistical info
     
Price	Stock
count	50.000000	50.00000
mean	37894.240000	92.42000
std	25035.901152	52.41245
min	1266.000000	5.00000
25%	14567.750000	53.00000
50%	42794.000000	81.50000
75%	61647.500000	135.75000
max	79898.000000	192.00000

df.describe(include='object')
     
Product	Brand
count	50	50
unique	19	10
top	Laptop	SkyLink
freq	5	7

#To get the unique values in a column
df['Product'].unique()
     
array(['Monitor', 'Bluetooth Speaker', 'Laptop', 'Webcam', 'Headphones',
       'USB Cable', 'Wireless Earbuds', 'Hard Drive', 'SSD', 'Tablet',
       'Printer', 'Router', 'Drone', 'Projector', 'Smartwatch',
       'Gaming Mouse', 'Power Bank', 'Smartphone', 'Microphone'],
      dtype=object)

df['Brand'].unique()
     
array(['EchoBoom', 'SoundMax', 'SkyLink', 'TechNova', 'ByteCore', 'VoltX',
       'NextGen', 'PixelPro', 'NovaTech', 'TimeTrack'], dtype=object)

#to get the count of unique values in a column
print(len(df['Product'].unique()))
print(len(df['Brand'].unique()))
     
19
10

#we want to get the count of each category in a column'
df['Product'].value_counts()
     
count
Product	
Laptop	5
Projector	4
Webcam	4
Smartphone	4
Monitor	3
SSD	3
Headphones	3
Wireless Earbuds	3
Drone	3
Hard Drive	3
Bluetooth Speaker	2
Printer	2
Tablet	2
USB Cable	2
Router	2
Gaming Mouse	2
Smartwatch	1
Power Bank	1
Microphone	1

dtype: int64

df['Brand'].value_counts()
     
count
Brand	
SkyLink	7
VoltX	6
NextGen	6
SoundMax	5
ByteCore	5
TechNova	5
PixelPro	5
EchoBoom	4
TimeTrack	4
NovaTech	3

dtype: int64

df['BestSeller'].value_counts()
     
count
BestSeller	
True	27
False	23

dtype: int64

#Locate values
df['Product']  #Accessing Single column
df[['Product','Brand']]  #Accessing multiple columns
     
Product	Brand
0	Monitor	EchoBoom
1	Bluetooth Speaker	SoundMax
2	Laptop	SkyLink
3	Webcam	EchoBoom
4	Headphones	TechNova
5	Webcam	SkyLink
6	USB Cable	ByteCore
7	Wireless Earbuds	ByteCore
8	USB Cable	VoltX
9	Hard Drive	SkyLink
10	Laptop	NextGen
11	Laptop	SoundMax
12	SSD	NextGen
13	Tablet	SoundMax
14	Printer	PixelPro
15	Router	EchoBoom
16	Router	SkyLink
17	Drone	SkyLink
18	Projector	VoltX
19	Webcam	VoltX
20	Projector	TechNova
21	Monitor	SkyLink
22	Smartwatch	NovaTech
23	Gaming Mouse	TimeTrack
24	Headphones	TechNova
25	Projector	PixelPro
26	Power Bank	EchoBoom
27	Smartphone	VoltX
28	SSD	NovaTech
29	Wireless Earbuds	PixelPro
30	Webcam	NovaTech
31	Laptop	PixelPro
32	Gaming Mouse	TimeTrack
33	Drone	SoundMax
34	Smartphone	TimeTrack
35	Bluetooth Speaker	TechNova
36	Wireless Earbuds	NextGen
37	Drone	SoundMax
38	Tablet	NextGen
39	Hard Drive	NextGen
40	Hard Drive	SkyLink
41	Microphone	ByteCore
42	Projector	PixelPro
43	Monitor	ByteCore
44	Laptop	ByteCore
45	Headphones	TechNova
46	Smartphone	TimeTrack
47	SSD	VoltX
48	Printer	NextGen
49	Smartphone	VoltX

#Accessing indexwise data
df.loc[10]
     
10
Product	Laptop
Brand	NextGen
Price	53616
Stock	24
BestSeller	False

dtype: object

df.loc[[10,20,30]]
     
Product	Brand	Price	Stock	BestSeller
10	Laptop	NextGen	53616	24	False
20	Projector	TechNova	57509	73	False
30	Webcam	NovaTech	63799	28	True

df.loc[[10,20,30]][['Brand','Stock']]
     
Brand	Stock
10	NextGen	24
20	TechNova	73
30	NovaTech	28

#sorting values
df.sort_values("Price") #by default ascending order
df.sort_values("Price",ascending=False)
     
Product	Brand	Price	Stock	BestSeller
14	Printer	PixelPro	79898	63	True
8	USB Cable	VoltX	77217	173	True
15	Router	EchoBoom	74190	127	True
21	Monitor	SkyLink	73788	52	True
18	Projector	VoltX	72679	81	True
39	Hard Drive	NextGen	72236	34	True
2	Laptop	SkyLink	65982	152	False
9	Hard Drive	SkyLink	65798	146	True
45	Headphones	TechNova	64078	143	True
30	Webcam	NovaTech	63799	28	True
27	Smartphone	VoltX	63764	24	True
49	Smartphone	VoltX	63451	130	False
16	Router	SkyLink	63027	66	True
20	Projector	TechNova	57509	73	False
25	Projector	PixelPro	54897	157	False
10	Laptop	NextGen	53616	24	False
4	Headphones	TechNova	53477	61	False
28	SSD	NovaTech	53013	25	False
41	Microphone	ByteCore	48817	138	True
5	Webcam	SkyLink	48180	104	False
46	Smartphone	TimeTrack	46200	94	True
7	Wireless Earbuds	ByteCore	45812	82	True
6	USB Cable	ByteCore	45096	63	False
3	Webcam	EchoBoom	44852	115	False
0	Monitor	EchoBoom	43625	182	True
32	Gaming Mouse	TimeTrack	41963	101	False
29	Wireless Earbuds	PixelPro	39122	30	False
34	Smartphone	TimeTrack	35150	44	False
12	SSD	NextGen	32934	81	False
36	Wireless Earbuds	NextGen	27632	56	False
31	Laptop	PixelPro	26906	24	True
37	Drone	SoundMax	23211	184	False
17	Drone	SkyLink	21901	109	True
42	Projector	PixelPro	19005	136	False
48	Printer	NextGen	17706	169	True
19	Webcam	VoltX	17138	83	False
11	Laptop	SoundMax	15764	116	True
43	Monitor	ByteCore	14169	145	False
38	Tablet	NextGen	10142	77	True
1	Bluetooth Speaker	SoundMax	10067	117	True
24	Headphones	TechNova	9591	20	False
26	Power Bank	EchoBoom	8318	187	True
40	Hard Drive	SkyLink	8179	63	True
35	Bluetooth Speaker	TechNova	4649	56	False
44	Laptop	ByteCore	4447	70	True
33	Drone	SoundMax	3968	135	False
13	Tablet	SoundMax	2826	42	True
23	Gaming Mouse	TimeTrack	2098	42	True
22	Smartwatch	NovaTech	1559	192	False
47	SSD	VoltX	1266	5	True

#Ranking
df['Rank'] = df['Price'].rank()  #by default it follows method = 'average'
df
     
Product	Brand	Price	Stock	BestSeller	Rank
0	Monitor	EchoBoom	43625	182	True	26.0
1	Bluetooth Speaker	SoundMax	10067	117	True	11.0
2	Laptop	SkyLink	65982	152	False	44.0
3	Webcam	EchoBoom	44852	115	False	27.0
4	Headphones	TechNova	53477	61	False	34.0
5	Webcam	SkyLink	48180	104	False	31.0
6	USB Cable	ByteCore	45096	63	False	28.0
7	Wireless Earbuds	ByteCore	45812	82	True	29.0
8	USB Cable	VoltX	77217	173	True	49.0
9	Hard Drive	SkyLink	65798	146	True	43.0
10	Laptop	NextGen	53616	24	False	35.0
11	Laptop	SoundMax	15764	116	True	14.0
12	SSD	NextGen	32934	81	False	22.0
13	Tablet	SoundMax	2826	42	True	4.0
14	Printer	PixelPro	79898	63	True	50.0
15	Router	EchoBoom	74190	127	True	48.0
16	Router	SkyLink	63027	66	True	38.0
17	Drone	SkyLink	21901	109	True	18.0
18	Projector	VoltX	72679	81	True	46.0
19	Webcam	VoltX	17138	83	False	15.0
20	Projector	TechNova	57509	73	False	37.0
21	Monitor	SkyLink	73788	52	True	47.0
22	Smartwatch	NovaTech	1559	192	False	2.0
23	Gaming Mouse	TimeTrack	2098	42	True	3.0
24	Headphones	TechNova	9591	20	False	10.0
25	Projector	PixelPro	54897	157	False	36.0
26	Power Bank	EchoBoom	8318	187	True	9.0
27	Smartphone	VoltX	63764	24	True	40.0
28	SSD	NovaTech	53013	25	False	33.0
29	Wireless Earbuds	PixelPro	39122	30	False	24.0
30	Webcam	NovaTech	63799	28	True	41.0
31	Laptop	PixelPro	26906	24	True	20.0
32	Gaming Mouse	TimeTrack	41963	101	False	25.0
33	Drone	SoundMax	3968	135	False	5.0
34	Smartphone	TimeTrack	35150	44	False	23.0
35	Bluetooth Speaker	TechNova	4649	56	False	7.0
36	Wireless Earbuds	NextGen	27632	56	False	21.0
37	Drone	SoundMax	23211	184	False	19.0
38	Tablet	NextGen	10142	77	True	12.0
39	Hard Drive	NextGen	72236	34	True	45.0
40	Hard Drive	SkyLink	8179	63	True	8.0
41	Microphone	ByteCore	48817	138	True	32.0
42	Projector	PixelPro	19005	136	False	17.0
43	Monitor	ByteCore	14169	145	False	13.0
44	Laptop	ByteCore	4447	70	True	6.0
45	Headphones	TechNova	64078	143	True	42.0
46	Smartphone	TimeTrack	46200	94	True	30.0
47	SSD	VoltX	1266	5	True	1.0
48	Printer	NextGen	17706	169	True	16.0
49	Smartphone	VoltX	63451	130	False	39.0

df.groupby('Brand').agg({'Price':['min','max','mean']})
     
Price
min	max	mean
Brand			
ByteCore	4447	48817	31668.200000
EchoBoom	8318	74190	42746.250000
NextGen	10142	72236	35711.000000
NovaTech	1559	63799	39457.000000
PixelPro	19005	79898	43965.600000
SkyLink	8179	73788	49550.714286
SoundMax	2826	23211	11167.200000
TechNova	4649	64078	37860.800000
TimeTrack	2098	46200	31352.750000
VoltX	1266	77217	49252.500000

#Data Visualization.. --> matplotlib (Mathematical Plotting library)
#!pip install matplotlib
import matplotlib.pyplot as plt
     

df.plot(x='Brand',y='Price',kind='scatter',color='red',title='Product vs Price Distribution')
plt.xticks(rotation=90)
plt.show()
     


#bar plot --> rectangular bars over data
months = ['Sep','Oct','Nov','Dec']
sales = [2500,3000,3500,4000]
plt.bar(months,sales,color='blue')
plt.xlabel("Months")
plt.ylabel("Sales")
plt.title('Sales Analysis')
plt.show()
     


#Piechart --> proportions,percentages as slices over a circle
companies = ['Apple','Samsung','Anthropic','Nokia','Nvidia']
shares = [250,150,500,135,255]
plt.pie(shares,labels=companies,autopct='%.1f%%')
plt.title("Share Prices")
plt.legend()
plt.show()
     


#requests module to connect to the server
!pip install requests
#Web Scraping --> It is the process of extraction of data from websites
#beautifulsoup
!pip install bs4
#We use requests module to connect the website
#it returns some status --> content
#we use beautifulsoup to extract html code
     
Requirement already satisfied: requests in /usr/local/lib/python3.13/dist-packages (2.34.2)
Requirement already satisfied: charset_normalizer<4,>=2 in /usr/local/lib/python3.13/dist-packages (from requests) (3.4.9)
Requirement already satisfied: idna<4,>=2.5 in /usr/local/lib/python3.13/dist-packages (from requests) (3.22)
Requirement already satisfied: urllib3<3,>=1.26 in /usr/local/lib/python3.13/dist-packages (from requests) (2.8.1)
Requirement already satisfied: certifi>=2023.5.7 in /usr/local/lib/python3.13/dist-packages (from requests) (2026.11.20)
Collecting bs4
  Downloading bs4-0.0.2-py2.py3-none-any.whl.metadata (411 bytes)
Requirement already satisfied: beautifulsoup4 in /usr/local/lib/python3.13/dist-packages (from bs4) (4.13.5)
Requirement already satisfied: soupsieve>1.2 in /usr/local/lib/python3.13/dist-packages (from beautifulsoup4->bs4) (4.1.5)
Requirement already satisfied: typing-extensions>=4.0.0 in /usr/local/lib/python3.13/dist-packages (from beautifulsoup4->bs4) (4.16.0)
Downloading bs4-0.0.2-py2.py3-none-any.whl (1.2 kB)
Installing collected packages: bs4
Successfully installed bs4-0.0.2

import requests
from bs4 import BeautifulSoup
     

url = "https://codegnan.com/"
g = requests.get(url)  #returns the response
g
     
<Response [200]>

g.content
soup = BeautifulSoup(g.text,'html')
soup
     
<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1" name="viewport"/>
<link href="https://gmpg.org/xfn/11" rel="profile"/>
<meta content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" name="robots"/>
<!-- This site is optimized with the Yoast SEO plugin v29.0 - https://yoast.com/product/yoast-seo-wordpress/ -->
<title>Codegnan: Online &amp; classroom IT training institute (India)</title>
<meta content="Codegnan offers finishing schools for students starting their career in tech. Become job-ready with our expert trainer led online and classroom IT courses." name="description"/>
<link href="https://codegnan.com/" rel="canonical"/>
<meta content="en_US" property="og:locale"/>
<meta content="website" property="og:type"/>
<meta content="Codegnan: Online &amp; classroom IT training institute (India)" property="og:title"/>
<meta content="Codegnan offers finishing schools for students starting their career in tech. Become job-ready with our expert trainer led online and classroom IT courses." property="og:description"/>
<meta content="https://codegnan.com/" property="og:url"/>
<meta content="Codegnan" property="og:site_name"/>
<meta content="https://www.facebook.com/codegnan/" property="article:publisher"/>
<meta content="2026-10-16T11:12:24+00:00" property="article:modified_time"/>
<meta content="https://codegnan.com/wp-content/uploads/2026/05/codegnan-students-placed.png" property="og:image"/>
<meta content="919" property="og:image:width"/>
<meta content="404" property="og:image:height"/>
<meta content="image/png" property="og:image:type"/>
<meta content="summary_large_image" name="twitter:card"/>
<meta content="@codegnandotcom" name="twitter:site"/>
<script class="yoast-schema-graph" type="application/ld+json">{"@context":"https:\/\/schema.org","@graph":[{"@type":"WebPage","@id":"https:\/\/codegnan.com\/","url":"https:\/\/codegnan.com\/","name":"Codegnan: Online & classroom IT training institute (India)","isPartOf":{"@id":"https:\/\/codegnan.com\/#website"},"about":{"@id":"https:\/\/codegnan.com\/#organization"},"primaryImageOfPage":{"@id":"https:\/\/codegnan.com\/#primaryimage"},"image":{"@id":"https:\/\/codegnan.com\/#primaryimage"},"thumbnailUrl":"https:\/\/codegnan.com\/wp-content\/uploads\/2026\/05\/codegnan-students-placed.png","datePublished":"2025-11-06T09:27:52+00:00","dateModified":"2026-10-16T11:12:24+00:00","description":"Codegnan offers finishing schools for students starting their career in tech. Become job-ready with our expert trainer led online and classroom IT courses.","breadcrumb":{"@id":"https:\/\/codegnan.com\/#breadcrumb"},"inLanguage":"en-US","potentialAction":[{"@type":"ReadAction","target":["https:\/\/codegnan.com\/"]}]},{"@type":"ImageObject","inLanguage":"en-US","@id":"https:\/\/codegnan.com\/#primaryimage","url":"https:\/\/codegnan.com\/wp-content\/uploads\/2026\/05\/codegnan-students-placed.png","contentUrl":"https:\/\/codegnan.com\/wp-content\/uploads\/2026\/05\/codegnan-students-placed.png","width":919,"height":404,"caption":"Codegnan students placed"},{"@type":"BreadcrumbList","@id":"https:\/\/codegnan.com\/#breadcrumb","itemListElement":[{"@type":"ListItem","position":1,"name":"Home"}]},{"@type":"WebSite","@id":"https:\/\/codegnan.com\/#website","url":"https:\/\/codegnan.com\/","name":"Codegnan","description":"Where Talent Meets Opportunity","publisher":{"@id":"https:\/\/codegnan.com\/#organization"},"potentialAction":[{"@type":"SearchAction","target":{"@type":"EntryPoint","urlTemplate":"https:\/\/codegnan.com\/?s={search_term_string}"},"query-input":{"@type":"PropertyValueSpecification","valueRequired":true,"valueName":"search_term_string"}}],"inLanguage":"en-US"},{"@type":"Organization","@id":"https:\/\/codegnan.com\/#organization","name":"Codegnan","url":"https:\/\/codegnan.com\/","logo":{"@type":"ImageObject","inLanguage":"en-US","@id":"https:\/\/codegnan.com\/#\/schema\/logo\/image\/","url":"https:\/\/codegnan.com\/wp-content\/uploads\/2023\/05\/Codegnan-New-Logo.png","contentUrl":"https:\/\/codegnan.com\/wp-content\/uploads\/2023\/05\/Codegnan-New-Logo.png","width":420,"height":102,"caption":"Codegnan"},"image":{"@id":"https:\/\/codegnan.com\/#\/schema\/logo\/image\/"},"sameAs":["https:\/\/www.facebook.com\/codegnan\/","https:\/\/x.com\/codegnandotcom","https:\/\/www.linkedin.com\/company\/codegnan","https:\/\/www.instagram.com\/codegnan\/","https:\/\/t.me\/codegnan","https:\/\/www.youtube.com\/@Codegnan"]}]}</script>
<meta content="TItqbddOQH8Uq8OeViSOowV10X59vGKhU1JrxMyaXsw" name="google-site-verification"/>
<!-- / Yoast SEO plugin. -->
<link href="https://codegnan.com/feed/" rel="alternate" title="Codegnan » Feed" type="application/rss+xml"/>
<link href="https://codegnan.com/comments/feed/" rel="alternate" title="Codegnan » Comments Feed" type="application/rss+xml"/>
<link href="https://codegnan.com/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fcodegnan.com%2F" rel="alternate" title="oEmbed (JSON)" type="application/json+oembed"/>
<link href="https://codegnan.com/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fcodegnan.com%2F&amp;format=xml" rel="alternate" title="oEmbed (XML)" type="text/xml+oembed"/>
<script>	(()=>{try{var e,t=navigator.userAgent,r=0,n=(e,t,r)=>e.setAttribute(t,r),s=(e,t)=>e.removeAttribute(t),d='tagName',o='forEach',a='indexOf',i=location.href.includes('nonopt=1')||(navigator.platform[a]('x86_64')>-1&&0>t[a]('CrOS'))||t[a]('power')>-1||t[a]('rix')>-1;if(!i){document.documentElement.classList.add('makfast-opt')}}catch(i){console.error('An error occurred:',i)}})()</script><style>html:not(.makfast-opt):not(.w3_start),html:not(.makfast-opt):not(.w3_start) *, html:not(.makfast-opt):not(.w3_start) :before, html:not(.makfast-opt):not(.w3_start) :after{ font-family:unset !important; }</style><style id="wp-img-auto-sizes-contain-inline-css">
img:is([sizes=auto i],[sizes^="auto," i]){contain-intrinsic-size:3000px 1500px}
/*# sourceURL=wp-img-auto-sizes-contain-inline-css */
</style>
<style id="wp-emoji-styles-inline-css">

	img.wp-smiley, img.emoji {
		display: inline !important;
		border: none !important;
		box-shadow: none !important;
		height: 1em !important;
		width: 1em !important;
		margin: 0 0.07em !important;
		vertical-align: -0.1em !important;
		background: none !important;
		padding: 0 !important;
	}
/*# sourceURL=wp-emoji-styles-inline-css */
</style>
<style id="global-styles-inline-css">
:root{--wp--preset--aspect-ratio--square: 1;--wp--preset--aspect-ratio--4-3: 4/3;--wp--preset--aspect-ratio--3-4: 3/4;--wp--preset--aspect-ratio--3-2: 3/2;--wp--preset--aspect-ratio--2-3: 2/3;--wp--preset--aspect-ratio--16-9: 16/9;--wp--preset--aspect-ratio--9-16: 9/16;--wp--preset--color--black: #000000;--wp--preset--color--cyan-bluish-gray: #abb8c3;--wp--preset--color--white: #ffffff;--wp--preset--color--pale-pink: #f78da7;--wp--preset--color--vivid-red: #cf2e2e;--wp--preset--color--luminous-vivid-orange: #ff6900;--wp--preset--color--luminous-vivid-amber: #fcb900;--wp--preset--color--light-green-cyan: #7bdcb5;--wp--preset--color--vivid-green-cyan: #00d084;--wp--preset--color--pale-cyan-blue: #8ed1fc;--wp--preset--color--vivid-cyan-blue: #0693e3;--wp--preset--color--vivid-purple: #9b51e0;--wp--preset--gradient--vivid-cyan-blue-to-vivid-purple: linear-gradient(135deg,rgb(6,147,227) 0%,rgb(155,81,224) 100%);--wp--preset--gradient--light-green-cyan-to-vivid-green-cyan: linear-gradient(135deg,rgb(122,220,180) 0%,rgb(0,208,130) 100%);--wp--preset--gradient--luminous-vivid-amber-to-luminous-vivid-orange: linear-gradient(135deg,rgb(252,185,0) 0%,rgb(255,105,0) 100%);--wp--preset--gradient--luminous-vivid-orange-to-vivid-red: linear-gradient(135deg,rgb(255,105,0) 0%,rgb(207,46,46) 100%);--wp--preset--gradient--very-light-gray-to-cyan-bluish-gray: linear-gradient(135deg,rgb(238,238,238) 0%,rgb(169,184,195) 100%);--wp--preset--gradient--cool-to-warm-spectrum: linear-gradient(135deg,rgb(74,234,220) 0%,rgb(151,120,209) 20%,rgb(207,42,186) 40%,rgb(238,44,130) 60%,rgb(251,105,98) 80%,rgb(254,248,76) 100%);--wp--preset--gradient--blush-light-purple: linear-gradient(135deg,rgb(255,206,236) 0%,rgb(152,150,240) 100%);--wp--preset--gradient--blush-bordeaux: linear-gradient(135deg,rgb(254,205,165) 0%,rgb(254,45,45) 50%,rgb(107,0,62) 100%);--wp--preset--gradient--luminous-dusk: linear-gradient(135deg,rgb(255,203,112) 0%,rgb(199,81,192) 50%,rgb(65,88,208) 100%);--wp--preset--gradient--pale-ocean: linear-gradient(135deg,rgb(255,245,203) 0%,rgb(182,227,212) 50%,rgb(51,167,181) 100%);--wp--preset--gradient--electric-grass: linear-gradient(135deg,rgb(202,248,128) 0%,rgb(113,206,126) 100%);--wp--preset--gradient--midnight: linear-gradient(135deg,rgb(2,3,129) 0%,rgb(40,116,252) 100%);--wp--preset--font-size--small: 13px;--wp--preset--font-size--medium: 20px;--wp--preset--font-size--large: 36px;--wp--preset--font-size--x-large: 42px;--wp--preset--text-shadow--light: 0.05em 0.05em 0.1em rgba(0, 0, 0, 0.3);--wp--preset--text-shadow--strong: 0.1em 0.1em 0.25em rgba(0, 0, 0, 0.5);--wp--preset--spacing--20: 0.44rem;--wp--preset--spacing--30: 0.67rem;--wp--preset--spacing--40: 1rem;--wp--preset--spacing--50: 1.5rem;--wp--preset--spacing--60: 2.25rem;--wp--preset--spacing--70: 3.38rem;--wp--preset--spacing--80: 5.06rem;--wp--preset--shadow--natural: 6px 6px 9px rgba(0, 0, 0, 0.2);--wp--preset--shadow--deep: 12px 12px 50px rgba(0, 0, 0, 0.4);--wp--preset--shadow--sharp: 6px 6px 0px rgba(0, 0, 0, 0.2);--wp--preset--shadow--outlined: 6px 6px 0px -3px rgb(255, 255, 255), 6px 6px rgb(0, 0, 0);--wp--preset--shadow--crisp: 6px 6px 0px rgb(0, 0, 0);}.wp-block-button{--wp--preset--dimension--25: 25%;--wp--preset--dimension--50: 50%;--wp--preset--dimension--75: 75%;--wp--preset--dimension--100: 100%;}:root { --wp--style--global--content-size: 800px;--wp--style--global--wide-size: 1200px; }:where(body) { margin: 0; }.wp-site-blocks > .alignleft { float: left; margin-right: 2em; }.wp-site-blocks > .alignright { float: right; margin-left: 2em; }.wp-site-blocks > .aligncenter { justify-content: center; margin-left: auto; margin-right: auto; }:where(.wp-site-blocks) > * { margin-block-start: 24px; margin-block-end: 0; }:where(.wp-site-blocks) > :first-child { margin-block-start: 0; }:where(.wp-site-blocks) > :last-child { margin-block-end: 0; }:root { --wp--style--block-gap: 24px; }:root :where(.is-layout-flow) > :first-child{margin-block-start: 0;}:root :where(.is-layout-flow) > :last-child{margin-block-end: 0;}:root :where(.is-layout-flow) > *{margin-block-start: 24px;margin-block-end: 0;}:root :where(.is-layout-constrained) > :first-child{margin-block-start: 0;}:root :where(.is-layout-constrained) > :last-child{margin-block-end: 0;}:root :where(.is-layout-constrained) > *{margin-block-start: 24px;margin-block-end: 0;}:root :where(.is-layout-flex){gap: 24px;}:root :where(.is-layout-grid){gap: 24px;}.is-layout-flow > .alignleft{float: left;margin-left: 0;margin-right: 2em;}.is-layout-flow > .alignright{float: right;margin-left: 2em;margin-right: 0;}.is-layout-flow > .aligncenter{margin-left: auto !important;margin-right: auto !important;}.is-layout-constrained > .alignleft{float: left;margin-left: 0;margin-right: 2em;}.is-layout-constrained > .alignright{float: right;margin-left: 2em;margin-right: 0;}.is-layout-constrained > .aligncenter{margin-left: auto !important;margin-right: auto !important;}.is-layout-constrained > :where(:not(.alignleft):not(.alignright):not(.alignfull)){max-width: var(--wp--style--global--content-size);margin-left: auto !important;margin-right: auto !important;}.is-layout-constrained > .alignwide{max-width: var(--wp--style--global--wide-size);}body .is-layout-flex{display: flex;}.is-layout-flex{flex-wrap: wrap;align-items: center;}.is-layout-flex > :is(*, div){margin: 0;}body .is-layout-grid{display: grid;}.is-layout-grid > :is(*, div){margin: 0;}body{padding-top: 0px;padding-right: 0px;padding-bottom: 0px;padding-left: 0px;}:root :where(.wp-element-button, .wp-block-button__link){background-color: #32373c;border-width: 0;color: #fff;font-family: inherit;font-size: inherit;font-style: inherit;font-weight: inherit;letter-spacing: inherit;line-height: inherit;padding-top: calc(0.667em + 2px);padding-right: calc(1.333em + 2px);padding-bottom: calc(0.667em + 2px);padding-left: calc(1.333em + 2px);text-decoration: none;text-transform: inherit;}.has-black-color{color: var(--wp--preset--color--black) !important;}.has-cyan-bluish-gray-color{color: var(--wp--preset--color--cyan-bluish-gray) !important;}.has-white-color{color: var(--wp--preset--color--white) !important;}.has-pale-pink-color{color: var(--wp--preset--color--pale-pink) !important;}.has-vivid-red-color{color: var(--wp--preset--color--vivid-red) !important;}.has-luminous-vivid-orange-color{color: var(--wp--preset--color--luminous-vivid-orange) !important;}.has-luminous-vivid-amber-color{color: var(--wp--preset--color--luminous-vivid-amber) !important;}.has-light-green-cyan-color{color: var(--wp--preset--color--light-green-cyan) !important;}.has-vivid-green-cyan-color{color: var(--wp--preset--color--vivid-green-cyan) !important;}.has-pale-cyan-blue-color{color: var(--wp--preset--color--pale-cyan-blue) !important;}.has-vivid-cyan-blue-color{color: var(--wp--preset--color--vivid-cyan-blue) !important;}.has-vivid-purple-color{color: var(--wp--preset--color--vivid-purple) !important;}.has-black-background-color{background-color: var(--wp--preset--color--black) !important;}.has-cyan-bluish-gray-background-color{background-color: var(--wp--preset--color--cyan-bluish-gray) !important;}.has-white-background-color{background-color: var(--wp--preset--color--white) !important;}.has-pale-pink-background-color{background-color: var(--wp--preset--color--pale-pink) !important;}.has-vivid-red-background-color{background-color: var(--wp--preset--color--vivid-red) !important;}.has-luminous-vivid-orange-background-color{background-color: var(--wp--preset--color--luminous-vivid-orange) !important;}.has-luminous-vivid-amber-background-color{background-color: var(--wp--preset--color--luminous-vivid-amber) !important;}.has-light-green-cyan-background-color{background-color: var(--wp--preset--color--light-green-cyan) !important;}.has-vivid-green-cyan-background-color{background-color: var(--wp--preset--color--vivid-green-cyan) !important;}.has-pale-cyan-blue-background-color{background-color: var(--wp--preset--color--pale-cyan-blue) !important;}.has-vivid-cyan-blue-background-color{background-color: var(--wp--preset--color--vivid-cyan-blue) !important;}.has-vivid-purple-background-color{background-color: var(--wp--preset--color--vivid-purple) !important;}.has-black-border-color{border-color: var(--wp--preset--color--black) !important;}.has-cyan-bluish-gray-border-color{border-color: var(--wp--preset--color--cyan-bluish-gray) !important;}.has-white-border-color{border-color: var(--wp--preset--color--white) !important;}.has-pale-pink-border-color{border-color: var(--wp--preset--color--pale-pink) !important;}.has-vivid-red-border-color{border-color: var(--wp--preset--color--vivid-red) !important;}.has-luminous-vivid-orange-border-color{border-color: var(--wp--preset--color--luminous-vivid-orange) !important;}.has-luminous-vivid-amber-border-color{border-color: var(--wp--preset--color--luminous-vivid-amber) !important;}.has-light-green-cyan-border-color{border-color: var(--wp--preset--color--light-green-cyan) !important;}.has-vivid-green-cyan-border-color{border-color: var(--wp--preset--color--vivid-green-cyan) !important;}.has-pale-cyan-blue-border-color{border-color: var(--wp--preset--color--pale-cyan-blue) !important;}.has-vivid-cyan-blue-border-color{border-color: var(--wp--preset--color--vivid-cyan-blue) !important;}.has-vivid-purple-border-color{border-color: var(--wp--preset--color--vivid-purple) !important;}.has-vivid-cyan-blue-to-vivid-purple-gradient-background{background: var(--wp--preset--gradient--vivid-cyan-blue-to-vivid-purple) !important;}.has-light-green-cyan-to-vivid-green-cyan-gradient-background{background: var(--wp--preset--gradient--light-green-cyan-to-vivid-green-cyan) !important;}.has-luminous-vivid-amber-to-luminous-vivid-orange-gradient-background{background: var(--wp--preset--gradient--luminous-vivid-amber-to-luminous-vivid-orange) !important;}.has-luminous-vivid-orange-to-vivid-red-gradient-background{background: var(--wp--preset--gradient--luminous-vivid-orange-to-vivid-red) !important;}.has-very-light-gray-to-cyan-bluish-gray-gradient-background{background: var(--wp--preset--gradient--very-light-gray-to-cyan-bluish-gray) !important;}.has-cool-to-warm-spectrum-gradient-background{background: var(--wp--preset--gradient--cool-to-warm-spectrum) !important;}.has-blush-light-purple-gradient-background{background: var(--wp--preset--gradient--blush-light-purple) !important;}.has-blush-bordeaux-gradient-background{background: var(--wp--preset--gradient--blush-bordeaux) !important;}.has-luminous-dusk-gradient-background{background: var(--wp--preset--gradient--luminous-dusk) !important;}.has-pale-ocean-gradient-background{background: var(--wp--preset--gradient--pale-ocean) !important;}.has-electric-grass-gradient-background{background: var(--wp--preset--gradient--electric-grass) !important;}.has-midnight-gradient-background{background: var(--wp--preset--gradient--midnight) !important;}.has-small-font-size{font-size: var(--wp--preset--font-size--small) !important;}.has-medium-font-size{font-size: var(--wp--preset--font-size--medium) !important;}.has-large-font-size{font-size: var(--wp--preset--font-size--large) !important;}.has-x-large-font-size{font-size: var(--wp--preset--font-size--x-large) !important;}.has-light-text-shadow{text-shadow: var(--wp--preset--text-shadow--light) !important;}.has-strong-text-shadow{text-shadow: var(--wp--preset--text-shadow--strong) !important;}
:root :where(.wp-block-icon svg){width: 24px;}
:root :where(.wp-block-pullquote){font-size: 1.5em;line-height: 1.6;}
/*# sourceURL=global-styles-inline-css */
</style>
<link as="image" href="https://codegnan.com/wp-content/w3-webp/uploads/2023/05/Codegnan-New-Logo.pngw3.webp" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-theme-child-master/css/blog-searchmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-elementor/assets/css/resetmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-elementor/assets/css/thememob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-elementor/assets/css/header-footermob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/frontend.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-10mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-image.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-nav-menu.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-39732mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-form.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-heading.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-icon-list.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-icon-box.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-social-icons.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/conditionals/apple-webkit.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/conditionals/popup.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/eicons/css/elementor-icons.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/all.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/v4-shims.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-25332mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28186mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28183mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-30491mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-42162mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-image-box.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-counter.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/swiper/v8/css/swiper.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/conditionals/e-swiper.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-image-carousel.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-video.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-media-carousel.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-carousel-module-base.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-lottie.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-loop-common.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-loop-carousel.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-nested-accordion.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-23411mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/base-desktopmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/local-50287-frontend-desktopmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/base-mobilemob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-23385mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-23434mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-54886mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-theme-child-master/stylemob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/google-fonts/css/intermob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/google-fonts/css/poppinsmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/google-fonts/css/ibmplexsansmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/fontawesome.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/solid.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/brands.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-theme-child-master/swiper-bundle.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/trustindex-google-widgetmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28416mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-35250mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-25729mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-nested-carousel.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-29234mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28214mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28146mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-post-info.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/regular.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-divider.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28236mob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/telephone-field-for-elementor-forms/lib/css/intlTelInput.minmob.css" rel="preload"/><link as="style" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/telephone-field-for-elementor-forms/lib/css/elementor-telmob.css" rel="preload"/><script>var w3GoogleFont=[];</script><script>var w3elem = window.innerWidth<768?'touchstart':'click';var w3LazyloadByPx=200, w3LazyloadJs = 1, w3JsIsExcluded = 0, w3Inp = 0,w3ExcludedJs=0;var w3pageshow="";!function(){var t=EventTarget.prototype.addEventListener;let e=[],n=[];function i(t){n.click.push(t.target)}function s(t,i){i>3||n[t].forEach(function(a){var r=0;if(e[t].forEach(function(t){o(t,a)&&(r=1)}),!window.w3Html.eventEcr.includes(a)&&!r&&void 0!==a.click)return window.w3Html.eventEcr.push(a),a.click();window.w3Html.eventEcr.includes(a)||r||void 0!==a.click||["HTML","BODY"].includes(a.parentNode.tagName)||(n[t]=[],n[t].push(a.parentNode),s(t,i++))})}function o(t,e){return t==e||"string"==typeof e.tagName&&!["HTML","BODY"].includes(e.tagName)&&o(t,e.parentNode)}e.click=[],n.click=[],n.touchstart=[],window.w3Html=[],window.w3Html.eventEcr=[],window.w3Html.class="",window.w3Html["css-preloaded"]=0,window.w3Html["data-css"]=0,window.w3Html["data-css-loaded"]=0,"onpageshow"in window&&(window.onpageshow=function(t){w3pageshow=t}),EventTarget.prototype.addEventListener=function(n,i,s){["click","touchstart","keydown","keyup","input","blur","focus","pointerup","pointerdown"].includes(n)&&(-1==window.w3Html.class.indexOf("w3_start")&&["click","touchstart"].includes(n)&&e.click.push(this),w3Inp&&["keydown","keyup","input","blur","pointerup","pointerdown"].includes(n)&&-1==i.toString().indexOf("preventDefault")&&-1==i.toString().indexOf("stopPropagation(")&&-1==i.toString().indexOf("event.dispatch.apply")&&(null==s||null!=s&&"boolean"!=typeof s.passive)&&((s=null!=s?s:[]).passive=!0)),w3Inp&&-1!=window.location.href.indexOf("?test-inp=")&&console.log("rocket",this,n,i,s),t.call(this,n,i,s)},document.querySelector("html").addEventListener("click",i,{passive:!0}),window.addEventListener("w3-load",function t(){return-1!=window.w3Html.class.indexOf("jsload")?(document.querySelector("html").removeEventListener("click",i),setTimeout(function(){s("click",0)},100)):setTimeout(function(){t()},50)},{passive:!0})}();class w3LoadScripts{constructor(t){this.triggerEvents=t,this.eventOptions={passive:!0},this.userEventListener=this.triggerListener.bind(this),this.lazyTrigger,this.styleLoadFired,this.lazyScriptsLoadFired=0,this.scriptsLoadFired=0,this.excluded_js=w3ExcludedJs,this.w3LazyloadJs=w3LazyloadJs,this.w3_fonts="undefined"!=typeof w3GoogleFont?w3GoogleFont:[],this.w3Styles=[],this.w3Scripts={normal:[],async:[],defer:[],lazy:[]},this.allJQueries=[],this.validScriptAttributes=new Set(["src","type","async","defer","crossorigin","integrity","nomodule","referrerpolicy","nonce","id"])}userEventsAdd(t){this.triggerEvents.forEach(e=>window.addEventListener(e,t.userEventListener,t.eventOptions))}userEventsRemove(t){this.triggerEvents.forEach(e=>window.removeEventListener(e,t.userEventListener,t.eventOptions))}async triggerListener(t){this.userEventsRemove(this),setTimeout(t=>{t.callEvents()},10,this)}callEvents(){this.lazyScriptsLoadFired=1,this.addHtmlClass("w3_user"),"loading"===document.readyState?(document.addEventListener("DOMContentLoaded",this.loadStyleResources.bind(this)),!this.scriptsLoadFire&&document.addEventListener("DOMContentLoaded",this.loadResources.bind(this))):(this.loadStyleResources(),!this.scriptsLoadFire&&this.loadResources())}async loadStyleResources(){this.styleLoadFired||(this.styleLoadFired=!0,this.registerStyles(),window.w3Html["data-css"]=this.w3Styles.length,this.preloadScripts(this.w3Styles),this.loadStylesPreloaded(),this.loadFonts(this.w3_fonts))}async loadStylesPreloaded(){setTimeout(function(t){1==window.w3Html["css-preloaded"]?t.loadStyles(t.w3Styles):t.loadStylesPreloaded()},100,this)}async loadResources(){this.scriptsLoadFired||(this.scriptsLoadFired=!0,this.holdEventListeners(),this.exeDocumentWrite(),this.registerScripts(),this.addHtmlClass("w3_start"),"function"==typeof w3EventsOnStartJs&&w3EventsOnStartJs(),this.preloadScripts(this.w3Scripts.normal),this.preloadScripts(this.w3Scripts.defer),this.preloadScripts(this.w3Scripts.async),await this.loadScripts(this.w3Scripts.normal),await this.loadScripts(this.w3Scripts.defer),await this.loadScripts(this.w3Scripts.async),await this.executeDomcontentloaded(),await this.executeWindowLoad(),window.dispatchEvent(new Event("w3-scripts-loaded")),this.addHtmlClass("w3_js"),"function"==typeof w3EventsOnEndJs&&w3EventsOnEndJs(),this.lazyTrigger=setInterval(this.w3TriggerLazyScript,500,this))}async w3TriggerLazyScript(t){t.lazyScriptsLoadFired&&(await t.loadScripts(t.w3Scripts.lazy),t.addHtmlClass("jsload"),clearInterval(t.lazyTrigger))}addHtmlClass(t){document.getElementsByTagName("html")[0].classList.add(t),window.w3Html.class+=" "+t}registerScripts(){document.querySelectorAll("script[type=lazyJs]").forEach(t=>{t.hasAttribute("src")?t.hasAttribute("async")&&!1!==t.async?this.w3Scripts.async.push(t):t.hasAttribute("defer")&&!1!==t.defer||"module"===t.getAttribute("data-w3-type")?this.w3Scripts.defer.push(t):this.w3Scripts.normal.push(t):this.w3Scripts.normal.push(t)}),document.querySelectorAll("script[type=lazyExJs]").forEach(t=>{this.w3Scripts.lazy.push(t)})}registerStyles(){document.querySelectorAll("link[data-href]").forEach(t=>{this.w3Styles.push(t)})}async executeScript(t){return new Promise((e,n)=>{const i=document.createElement("script");if([...t.attributes].forEach(t=>{let e=t.nodeName;"type"!==e&&"data-cfasync"!=e&&("data-w3-type"===e&&(e="type"),(-1!=e.indexOf("data-")||-1==e.indexOf("data-")&&this.validScriptAttributes.has(e))&&i.setAttribute(e,t.nodeValue))}),t.hasAttribute("src")){i.removeAttribute("defer"),i.setAttribute("async","async");const t=i.getAttribute("type");"text/javascript"!=t&&"application/javascript"!=t&&"module"!=t&&i.setAttribute("type","text/javascript"),i.onload=t=>{i.loaded=!0,e()},i.onerror=t=>{i.loaded=!0,e()},setTimeout(()=>{null==i.loaded&&e()},3e3)}else setTimeout(()=>{i.text=t.text,e()},10);setTimeout(()=>{null!==t.parentNode?t.parentNode.replaceChild(i,t):document.head.appendChild(i)},10)})}async executeStyles(t){return function(t){t.href=t.getAttribute("data-href"),t.removeAttribute("data-href"),t.rel="stylesheet"}(t)}async loadScripts(t){const e=t.shift();return e?(await this.executeScript(e),this.loadScripts(t)):Promise.resolve()}async loadStyles(t){const e=t.shift();return e?(this.executeStyles(e),this.loadStyles(t)):"loaded"}async loadFonts(t){var e=document.createDocumentFragment();t.forEach(t=>{const n=document.createElement("link");n.href=t,n.rel="stylesheet",e.appendChild(n)}),document.head.appendChild(e)}preloadScripts(t){var e=document.createDocumentFragment(),n=0,i=this;[...t].forEach(s=>{const o=s.getAttribute("src"),a=s.getAttribute("data-href"),r=s.getAttribute("data-w3-type");if(o){const t=document.createElement("link");t.href=o,t.rel="module"==r?"modulepreload":"preload",t.as="script",e.appendChild(t)}else if(a){const s=document.createElement("link");s.href=a,s.rel="preload",s.as="style",n++,t.length==n&&(s.dataset.last=1),e.appendChild(s),s.onload=function(){fetch(this.href,{mode:"no-cors"}).then(t=>t.blob()).then(t=>{i.updateCssLoader()}).catch(t=>{i.updateCssLoader()})},s.onerror=function(){i.updateCssLoader()}}}),document.head.appendChild(e)}updateCssLoader(){window.w3Html["data-css-loaded"]=window.w3Html["data-css-loaded"]+1,window.w3Html["data-css"]==window.w3Html["data-css-loaded"]&&(window.w3Html["css-preloaded"]=1)}holdEventListeners(){let t={};function e(e,n){const i=Object.getOwnPropertyDescriptor(e,"addEventListener");(null==i||i.writable)&&(!function(e){function n(n){return t[e].eventsToRewrite.indexOf(n)>=0?"w3-"+n:n}t[e]||(t[e]={originalFunctions:{add:e.addEventListener,remove:e.removeEventListener},eventsToRewrite:[]},e.addEventListener=function(){arguments[0]=n(arguments[0]),t[e].originalFunctions.add.apply(e,arguments)},e.removeEventListener=function(){arguments[0]=n(arguments[0]),t[e].originalFunctions.remove.apply(e,arguments)})}(e),t[e].eventsToRewrite.push(n))}function n(t,e){let n=t[e];Object.defineProperty(t,e,{get:()=>n||function(){},set(i){t["w3"+e]=n=i}})}e(document,"DOMContentLoaded"),e(window,"DOMContentLoaded"),e(window,"load"),e(window,"pageshow"),e(document,"readystatechange"),n(document,"onreadystatechange"),n(window,"onload"),n(window,"onpageshow")}bindFunc(t,e,n){if(-1==window.w3Html.class.indexOf("w3_js"))return setTimeout(function(t,e,n,i){t.bindFunc(e,n,i)},50,this,t,e,n);t.bind(e)(n)}holdJquery(t){let e=window.jQuery;Object.defineProperty(window,"jQuery",{get:()=>e,set(n){if(n&&n.fn&&!t.allJQueries.includes(n)){n.fn.ready=n.fn.init.prototype.ready=function(e){if(void 0!==e)return t.scriptsLoadFired?t.domReadyFired?t.bindFunc(e,document,n):document.addEventListener("w3-DOMContentLoaded",()=>t.bindFunc(e,document,n)):document.addEventListener("DOMContentLoaded",()=>e.bind(document)(n)),n(document)};const e=n.fn.on;n.fn.on=n.fn.init.prototype.on=function(){if("ready"==arguments[0]||"w3-DOMContentLoad"==arguments[0]){if(this[0]!==document)return e.apply(this,arguments),this;if("string"!=typeof arguments[1])return t.bindFunc(arguments[1],document,n)}if(this[0]===window){function i(t){return t.split(" ").map(t=>"load"===t||0===t.indexOf("load")?"w3-jquery-load":t).join(" ")}"string"==typeof arguments[0]||arguments[0]instanceof String?arguments[0]=i(arguments[0]):"object"==typeof arguments[0]&&Object.keys(arguments[0]).forEach(t=>{Object.assign(arguments[0],{[i(t)]:arguments[0][t]})[t]})}return e.apply(this,arguments),this},t.allJQueries.push(n)}e=n}})}async executeDomcontentloaded(){this.domReadyFired=!0,document.w3readyState=document.readyState,await this.repaintFrame(),document.dispatchEvent(new Event("w3-DOMContentLoaded")),await this.repaintFrame(),window.dispatchEvent(new Event("w3-DOMContentLoaded")),await this.repaintFrame(),document.dispatchEvent(new Event("w3-readystatechange")),await this.repaintFrame(),document.w3onreadystatechange&&document.w3onreadystatechange()}async executeWindowLoad(){if(-1==window.w3Html.class.indexOf("w3_js"))return setTimeout(function(t){t.executeWindowLoad()},10,this);await this.repaintFrame(),setTimeout(function(){window.dispatchEvent(new Event("w3-load"))},100),await this.repaintFrame(),window.w3onload&&window.w3onload(),await this.repaintFrame(),this.allJQueries.forEach(t=>t(window).trigger("w3-jquery-load")),window.dispatchEvent(new Event("w3-pageshow")),await this.repaintFrame(),window.w3onpageshow&&window.w3onpageshow(w3pageshow)}exeDocumentWrite(){const t=new Map;document.write=document.writeln=function(e){const n=document.currentScript,i=document.createRange(),s=n.parentElement;let o=t.get(n);void 0===o&&(o=n.nextSibling,t.set(n,o));const a=document.createDocumentFragment();i.setStart(a,0),a.appendChild(i.createContextualFragment(e)),s.insertBefore(a,o)}}async repaintFrame(){return new Promise(t=>requestAnimationFrame(t))}static execute(){const t=new w3LoadScripts(["keydown","mousemove","touchmove","touchstart","touchend","wheel"]);t.userEventsAdd(t),document.w3readyState="loading",t.holdJquery(t),(!t.w3LazyloadJs||window.scrollY>50||"complete"==document.readyState||"interactive"==document.readyState)&&t.triggerListener();const e=setInterval(function(t){null!=document.body&&(document.body.getBoundingClientRect().top<-30&&t.triggerListener(),clearInterval(e))},500,t)}}setTimeout(()=>{w3LoadScripts.execute()});</script><link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-theme-child-master/css/blog-searchmob.css" id="cg-blog-search-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-elementor/assets/css/resetmob.css" id="hello-elementor-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-elementor/assets/css/thememob.css" id="hello-elementor-theme-style-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-elementor/assets/css/header-footermob.css" id="hello-elementor-header-footer-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/frontend.minmob.css" id="elementor-frontend-css" media="all" rel="stylesheet"/>
<style id="elementor-frontend-inline-css">
.e-heading-base a, .e-paragraph-base a { all: unset; cursor: pointer; }.elementor :where(.e-svg-base) { width: var(--e-svg-width, 65px); height: var(--e-svg-height, 65px); }form[data-element_type="e-form"].form-state-success [data-element_type="e-form-success-message"],form[data-element_type="e-form"].form-state-error [data-element_type="e-form-error-message"]{ display: block; }.elementor-edit-mode [data-element_type="e-form-success-message"]:is(.elementor-element-editable, :has(.elementor-element-editable), :has(> .elementor-empty-view)),.elementor-edit-mode [data-element_type="e-form-error-message"]:is(.elementor-element-editable, :has(.elementor-element-editable), :has(> .elementor-empty-view)){ display: block; }.e-background-video { position: relative; overflow: hidden; }.e-background-video__media { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; pointer-events: none; z-index: 0; }.e-background-video__content { position: relative; z-index: 1; flex: 1 1 auto; }.elementor-edit-mode .e-background-video__content.e-atomic-element:has(> .elementor-empty-view) { display: flex; flex-direction: column; flex: 1 1 auto; min-height: 0; }.elementor-edit-mode .e-background-video__content.e-atomic-element:has(> .elementor-empty-view) > .elementor-empty-view.elementor-empty-view { position: relative; flex: 1 1 auto; min-height: 120px; height: auto; width: 100%; }.elementor-edit-mode .e-background-video__content.e-atomic-element:has(> .elementor-empty-view) > .elementor-empty-view > .elementor-first-add { position: absolute; inset: 0; width: 100%; height: 100%; }.e-background-video__controls { z-index: 2; }.e-background-video__play, .e-background-video__pause { appearance: none; -webkit-appearance: none; }.e-background-video.e-background-video--playing .e-background-video__play { display: none; }.e-background-video.e-background-video--paused .e-background-video__pause { display: none; }.e-background-video:not(.e-background-video--playing):not(.e-background-video--paused) .e-background-video__controls,.e-background-video:not(.e-background-video--playing):not(.e-background-video--paused) .e-background-video__play,.e-background-video:not(.e-background-video--playing):not(.e-background-video--paused) .e-background-video__pause { display: none; }.e-accordion-item-header-base { list-style: none; }.e-accordion-item-header-base::-webkit-details-marker { display: none; }.e-accordion-item-base { interpolate-size: allow-keywords; }.e-accordion-item-base::details-content {block-size: 0; overflow: hidden;transition: block-size .3s ease, content-visibility .3s ease allow-discrete;}.e-accordion-item-base[open]::details-content { block-size: auto; }.e-accordion-item-icon-base, .e-accordion-item-icon-open-base { --e-svg-width: auto; --e-svg-height: 100%; }:where(.e-accordion-item-icon-base, .e-accordion-item-icon-open-base) .e-svg-base { max-width: 100%; }.e-accordion-item-icon-base.e-accordion-item-icon-base .e-svg-base svg, .e-accordion-item-icon-open-base.e-accordion-item-icon-open-base .e-svg-base svg { width: auto !important; }.e-accordion-item-icon-base svg, .e-accordion-item-icon-open-base svg { transition: transform .3s ease; }.e-accordion-item-base:not([open]) > summary :is(.e-accordion-item-icon-base, .e-accordion-item-icon-open-base) svg { transform: rotate(var(--e-accordion-icon-rotation-closed)); }.e-accordion-item-base[open] > summary :is(.e-accordion-item-icon-base, .e-accordion-item-icon-open-base) svg { transform: rotate(var(--e-accordion-icon-rotation, 180deg)); }.e-accordion-item-header-base.e-accordion-item-header-base:has(> .e-accordion-item-icon-open-base) { display: grid; grid-template-columns: minmax(0, 1fr) auto; align-items: center; }.e-accordion-item-header-base:has(> .e-accordion-item-icon-open-base) > .e-accordion-item-title-base { grid-column: 1; grid-row: 1; }.e-accordion-item-header-base:has(> .e-accordion-item-icon-open-base) > :is(.e-accordion-item-icon-base, .e-accordion-item-icon-open-base) { grid-column: 2; grid-row: 1; }.e-accordion-item-base .e-accordion-item-icon-open-base.e-accordion-item-icon-open-base { visibility: hidden; }.e-accordion-item-base[open] > summary .e-accordion-item-icon-open-base { visibility: visible; }.e-accordion-item-base[open] > summary:has(.e-accordion-item-icon-open-base) .e-accordion-item-icon-base { visibility: hidden; }.e-list-item-marker-base { --e-svg-width: 0.6em; --e-svg-height: 0.6em; }:where(.e-list-item-marker-base) .e-svg-base { flex-shrink: 0; }.e-list-item-marker-base .e-svg-base svg { display: block; }
.e-form-textarea-base:not([data-resizable]) { resize: none; } .e-form-submit-button-base { cursor: pointer; box-sizing: border-box; } .e-ef1e6ca { display: none !important; } .elementor-editor-active .e-form-recaptcha-score-base { display: none !important; }
/*# sourceURL=elementor-frontend-inline-css */
</style>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-10mob.css" id="elementor-post-10-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-image.minmob.css" id="widget-image-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-nav-menu.minmob.css" id="widget-nav-menu-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-39732mob.css" id="elementor-post-39732-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-form.minmob.css" id="widget-form-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-heading.minmob.css" id="widget-heading-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-icon-list.minmob.css" id="widget-icon-list-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-icon-box.minmob.css" id="widget-icon-box-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-social-icons.minmob.css" id="widget-social-icons-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/conditionals/apple-webkit.minmob.css" id="e-apple-webkit-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/conditionals/popup.minmob.css" id="e-popup-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/eicons/css/elementor-icons.minmob.css" id="elementor-icons-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/all.minmob.css" id="font-awesome-5-all-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/v4-shims.minmob.css" id="font-awesome-4-shim-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-25332mob.css" id="elementor-post-25332-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28186mob.css" id="elementor-post-28186-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28183mob.css" id="elementor-post-28183-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-30491mob.css" id="elementor-post-30491-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-42162mob.css" id="elementor-post-42162-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-image-box.minmob.css" id="widget-image-box-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-counter.minmob.css" id="widget-counter-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/swiper/v8/css/swiper.minmob.css" id="swiper-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/conditionals/e-swiper.minmob.css" id="e-swiper-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-image-carousel.minmob.css" id="widget-image-carousel-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-video.minmob.css" id="widget-video-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-media-carousel.minmob.css" id="widget-media-carousel-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-carousel-module-base.minmob.css" id="widget-carousel-module-base-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-lottie.minmob.css" id="widget-lottie-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-loop-common.minmob.css" id="widget-loop-common-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-loop-carousel.minmob.css" id="widget-loop-carousel-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-nested-accordion.minmob.css" id="widget-nested-accordion-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-23411mob.css" id="elementor-post-23411-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/base-desktopmob.css" id="base-desktop-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/local-50287-frontend-desktopmob.css" id="local-50287-frontend-desktop-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/base-mobilemob.css" id="base-mobile-css" media="(max-width:767px)" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-23385mob.css" id="elementor-post-23385-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-23434mob.css" id="elementor-post-23434-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-54886mob.css" id="elementor-post-54886-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-theme-child-master/stylemob.css" id="hello-elementor-child-style-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/google-fonts/css/intermob.css" id="elementor-gf-local-inter-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/google-fonts/css/poppinsmob.css" id="elementor-gf-local-poppins-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/google-fonts/css/ibmplexsansmob.css" id="elementor-gf-local-ibmplexsans-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/fontawesome.minmob.css" id="elementor-icons-shared-0-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/solid.minmob.css" id="elementor-icons-fa-solid-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/brands.minmob.css" id="elementor-icons-fa-brands-css" media="all" rel="stylesheet"/>
<script id="jquery-core-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-includes/js/jquery/jquery.min.js" type="lazyJs"></script>
<script id="jquery-migrate-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-includes/js/jquery/jquery-migrate.min.js" type="lazyJs"></script>
<script id="font-awesome-4-shim-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor/assets/lib/font-awesome/js/v4-shims.min.js" type="lazyJs"></script>
<link href="https://codegnan.com/wp-json/" rel="https://api.w.org/"/><link href="https://codegnan.com/wp-json/wp/v2/pages/23411" rel="alternate" title="JSON" type="application/json"/><link href="https://codegnan.com/xmlrpc.php?rsd" rel="EditURI" title="RSD" type="application/rsd+xml"/>
<meta content="WordPress 7.2" name="generator"/>
<link href="https://codegnan.com/" rel="shortlink"/>
<meta content="eyJyIjoiMTowITc6MCEzMDowIiwibyI6Imh0dHBzOlwvXC9jb2RlZ25hbi5jb20/dGktb25saW5lLXVzZXJzLWdvb2dsZT0xJmFtcDtwPSUyRiZhbXA7X3dwbm9uY2U9ZWY0ZDI4ZGYyMCJ9" name="ti-site-data"/> <meta content="TItqbddOQH8Uq8OeViSOowV10X59vGKhU1JrxMyaXsw" name="google-site-verification"/>
<!-- Google tag (gtag.js) -->
<script async="" src="https://www.googletagmanager.com/gtag/js?id=G-E8X7G07KFM" type="lazyJs"></script>
<script type="lazyJs">
        window.dataLayer = window.dataLayer || [];
        function gtag(){dataLayer.push(arguments);}
        gtag('js', new Date());
        gtag('config', 'G-E8X7G07KFM');
        </script>
<!-- Google Tag Manager -->
<script type="lazyJs">
        (function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
        new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
        j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
        'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
        })(window,document,'script','dataLayer','GTM-MNVKG3TR');
        </script>
<script type="lazyJs">
            (function(c,l,a,r,i,t,y){
                c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
                t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
                y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
            })(window, document, "clarity", "script", "y893ft4lk8");
        </script>
<meta content="Elementor 4.4.3; features: additional_custom_breakpoints; settings: css_print_method-external, google_font-enabled, font_display-swap" name="generator"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/themes/hello-theme-child-master/swiper-bundle.minmob.css" rel="stylesheet"/>
<style>
				.e-con.e-parent:nth-of-type(n+4):not(.e-lazyloaded):not(.e-no-lazyload),
				.e-con.e-parent:nth-of-type(n+4):not(.e-lazyloaded):not(.e-no-lazyload) * {
					background-image: none !important;
				}
				@media screen and (max-height: 1024px) {
					.e-con.e-parent:nth-of-type(n+3):not(.e-lazyloaded):not(.e-no-lazyload),
					.e-con.e-parent:nth-of-type(n+3):not(.e-lazyloaded):not(.e-no-lazyload) * {
						background-image: none !important;
					}
				}
				@media screen and (max-height: 640px) {
					.e-con.e-parent:nth-of-type(n+2):not(.e-lazyloaded):not(.e-no-lazyload),
					.e-con.e-parent:nth-of-type(n+2):not(.e-lazyloaded):not(.e-no-lazyload) * {
						background-image: none !important;
					}
				}
			</style>
<link href="https://codegnan.com/wp-content/uploads/2023/05/favicon.jpg" rel="icon" sizes="32x32"/>
<link href="https://codegnan.com/wp-content/uploads/2023/05/favicon.jpg" rel="icon" sizes="192x192"/>
<link href="https://codegnan.com/wp-content/uploads/2023/05/favicon.jpg" rel="apple-touch-icon"/>
<meta content="https://codegnan.com/wp-content/uploads/2023/05/favicon.jpg" name="msapplication-TileImage"/>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [

    {
      "@type": "ItemList",
      "@id": "https://codegnan.com/#courses",

      "name": "Codegnan Featured Courses",

      "itemListElement": [

        {
          "@type": "ListItem",
          "position": 1,
          "item": {
            "@type": "Course",
            "name": "Java Full Stack Development",

            "description": "Master Java, Spring Boot, Microservices, and Cloud deployment with real projects.",

            "provider": {
              "@id": "https://codegnan.com/#organization"
            },

            "educationalCredentialAwarded": "Certification in Java Full Stack Development"
          }
        },

        {
          "@type": "ListItem",
          "position": 2,
          "item": {
            "@type": "Course",
            "name": "Python Full Stack Development",

            "description": "Comprehensive course covering Python, Flask, React, and MongoDB with placement assistance.",

            "provider": {
              "@id": "https://codegnan.com/#organization"
            },

            "educationalCredentialAwarded": "Certification in Python Full Stack Development"
          }
        },

        {
          "@type": "ListItem",
          "position": 3,
          "item": {
            "@type": "Course",
            "name": "Data Analytics",

            "description": "Learn Data Visualization, Statistical Analysis, and tools like Power BI, NumPy, and Pandas.",

            "provider": {
              "@id": "https://codegnan.com/#organization"
            },

            "educationalCredentialAwarded": "Certification in Data Analytics"
          }
        }

      ]
    },

    {
      "@type": "EducationalOccupationalProgram",
      "@id": "https://codegnan.com/#jap",

      "name": "Job Acceleration Program (JAP)",

      "description": "An intensive job acceleration program designed for final year students and graduates to secure software jobs with placement support.",

      "provider": {
        "@id": "https://codegnan.com/#organization"
      },

      "programPrerequisites": [
        "Any Degree",
        "Final Year Students",
        "Graduates"
      ],

      "occupationalCategory": [
        "Software Engineer",
        "Full Stack Developer"
      ]
    },

    {
      "@type": "VideoObject",
      "@id": "https://codegnan.com/#success-story-video",

      "name": "9.5 LPA Package in 4 Months with Proven Strategy! | Codegnan Success Story",

      "description": "Watch how a Codegnan student landed a 9.5 LPA package in just 4 months.",

      "thumbnailUrl": [
        "https://img.youtube.com/vi/KTeSdis-_gw/maxresdefault.jpg"
      ],

      "uploadDate": "2024-09-11T08:00:00+05:30",

      "duration": "PT2M15S",

      "contentUrl": "https://www.youtube.com/watch?v=KTeSdis-_gw",

      "embedUrl": "https://www.youtube.com/embed/KTeSdis-_gw",

      "publisher": {
        "@id": "https://codegnan.com/#organization"
      }
    }

  ]
}
</script>
<script type="application/ld+json">
        {
        "@context": "https://schema.org",
        "@type": "EducationalOrganization",

        "@id": "https://codegnan.com/#organization",

        "name": "Codegnan",

        "url": "https://codegnan.com/",

        "logo": {
            "@type": "ImageObject",
            "url": "https://codegnan.com/wp-content/uploads/2026/05/codegnan-log.png"
        },

        "email": "info@codegnan.com",

        "foundingDate": "2018",

        "sameAs": [
            "https://www.facebook.com/codegnan/",
            "https://twitter.com/codegnandotcom",
            "https://www.linkedin.com/company/codegnan",
            "https://www.youtube.com/@Codegnan",
            "https://yourstory.com/companies/codegnan",
            "https://www.crunchbase.com/organization/codegnan",
            "https://www.instagram.com/codegnan/"
        ],

        "founder": {
            "@type": "Person",

            "name": "Sairam Uppugundla",

            "image": "https://codegnan.com/wp-content/uploads/2023/10/Sairam-Uppugundla-codegnan.jpg",

            "url": "https://codegnan.com/sairam-uppugundla/",

            "sameAs": [
            "https://www.linkedin.com/in/sairam-uppugundla/",
            "https://www.crunchbase.com/person/sairam-uppugundla",
            "https://twitter.com/uppugandla"
            ]
        },

        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": "4.8",
            "reviewCount": "4500"
        },

        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "customer support",
            "telephone": "+916301341478",
            "email": "info@codegnan.com",
            "areaServed": "IN",
            "availableLanguage": [
            "English",
            "Telugu"
            ]
        },

        "department": [

            {
            "@type": "LocalBusiness",

            "name": "Codegnan Vijayawada",

            "telephone": "+916301341478",

            "address": {
                "@type": "PostalAddress",
                "streetAddress": "40-5-19/16, Prasad Naidu Complex, P.B.Siddhartha Busstop, Moghalrajpuram",
                "addressLocality": "Vijayawada",
                "addressRegion": "Andhra Pradesh",
                "postalCode": "520010",
                "addressCountry": "IN"
            }
            },

            {
            "@type": "LocalBusiness",

            "name": "Codegnan Hyderabad - Ameerpet",

            "telephone": "+918977544092",

            "address": {
                "@type": "PostalAddress",
                "streetAddress": "First Floor, 101, PANCOM Business Center, opp. to Chennai Shopping Mall",
                "addressLocality": "Ameerpet",
                "addressRegion": "Telangana",
                "postalCode": "500073",
                "addressCountry": "IN"
            }
            },

            {
            "@type": "LocalBusiness",

            "name": "Codegnan Hyderabad - JNTUH",

            "telephone": "+918977544092",

            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Kothwal Madhava Reddy Plaza, Beside Indian Oil Petrol Bunk",
                "addressLocality": "Nizampet X Roads",
                "addressRegion": "Telangana",
                "postalCode": "500072",
                "addressCountry": "IN"
            }
            },

            {
            "@type": "LocalBusiness",

            "name": "Codegnan Visakhapatnam",

            "telephone": "+919966992587",

            "address": {
                "@type": "PostalAddress",
                "streetAddress": "1st floor, ASN City Center, 1st Ln, opposite Bank of India, Dwaraka Nagar",
                "addressLocality": "Visakhapatnam",
                "addressRegion": "Andhra Pradesh",
                "postalCode": "530016",
                "addressCountry": "IN"
            }
            }

        ]
        }
        </script><style id="wp-custom-css">
h1 span, h2 span{
	color:#2333cb
}
.award-title h2 span{
	color:#fff;
}


@media(max-width:768px){
	.e-n-accordion-item-title span svg, 	.e-n-accordion-item-title span img{
    font-size:50px;
    width:18px !important;
    height:18px !important;
		min-width:18px !important;

}
	
body.postid-19902 table.has-fixed-layout {
	display:flex;
	flex-direction:column;
	}
}

@media (max-width: 767px) {
    .elementor-section {
        padding-top: 20px !important;
        padding-bottom: 20px !important;
    }
}

body.page-id-27412 details#e-n-accordion-item-1807 span.e-opened, details#e-n-accordion-item-1807 span.e-closed{
    width:22px
}

body.page-id-26402 .elementor-element-3318de6{
    background-size:cover;
    background-repeat:no-repeat;
}

.storeapps-swiper.mySwiper button.callback-btn:hover,.storeapps-swiper.mySwiper button.callback-btn:focus{
     background-color:#2f3dcf !important; 
}



.cgn-project-ideas-cta-content {
    flex-direction:column;
    gap: 10px !important;
}


.cgn-project-ideas-cta-2 .cgn-project-ideas-cta-title, .cgn-project-ideas-cta-2 .cgn-project-ideas-cta-description{
    color:#fff !important;
	text-align:center;
    
}

.cgn-project-ideas-cta-2{
	background-color:#2333cb !important
}

.cgn-salary-report-cta-inner {
    flex-direction: column;
    
}

.cgn-salary-report-cta-inner .cgn-salary-report-cta-title , .cgn-salary-report-cta-inner .cgn-salary-report-cta-description{
    text-align:center !important
}



@media(max-width:768px){
    .elementor.elementor-28186.elementor-location-popup h2 {
        font-size:20px !important;
    }
}

body.logged-in .codegnan-sticky-cta{
    display:none !important;
}
/* To remove the close icon from sticky banner in bottom */
div#codegnan-sticky-cta button.codegnan-sticky-cta__close{
    display:none;
}
</style>
<style id="w3_bg_load"></style><style>div[data-BgLz=1],div[data-BgLz=1]::before,div[data-BgLz=1]::before,section[data-BgLz=1],section[data-BgLz=1]::before,section[data-BgLz=1]::after,iframelazy[data-BgLz=1],iframe[data-BgLz=1]{background-image:none !important;}</style><style id="makfast-custom-css">@font-face { font-family:"Font Awesome 5 Free"; src:url('data:application/octet-stream;base64,d09GMgABAAAAAAJwAA4AAAAABeAAAAIYAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAP0ZGVE0cGh4GVgCCSggEEQgKgSCBKwsKAAE2AiQDEAQgBYMYBzcb6QQgHoVxY11iFaeYaKXeFg//vz++fe67byRGKgEMbSb+aUYEG53/mgwmwBDfX7pXxgP4QN6/VigVKGClFdHkPGAJUAwSeD7fTT87gg/grcEbMNCA5/OMo7U5kS1QgBwQpdv06ugwqDlQjzKCRiHgfnf/B3imv2/r2oFaaAJJKBRCRkKkp7FNqVranyqxVW4Xrw2M6iRldQBRDwAmregMqH/4UFT8rzAvnaSCABQo0IoFRnMEWnF1gyqykPiw5v9/5G9O3Y0CIKoQgEhIAICg2+qQ1iH+/5dABtVQoDV0BqiFPmwQOTeuWdbOM2qWNWbOeK1t2rM61nj6zOpI4+7PikbTdm3ocLLeybftK1dU9rkz8tatUaPR9JE/OiBMZxBrYcwTx42ogdKguBJjToW+g79Vs7fhqSrlQ0SL5PoUg5QMb1eJP1AP6skWgoP15j9YWHfw12o1s735BSVxJZ1ENQkE6STmZRBXBAAgx00dQNwkbioFssZskBACwxmAWvYIEKprxAJJqQdEobMHsurOo1TT3fwqqvuhELm60ACCpIY2KEzkI2vgjVITv2VVNPBnsbMeNdW3trLH4tU9LSWJPYRo1Mc2/bB8w87YkAgZPlESlyLVJJBSCRXyhVJ8pWSmjN14KKHxpZTQLPSCVBO9d4OQpH+GoZ29Kc2GUqVj4F2UKjC+kyDpNDfICClSraWrhqfdeqWlDgAA') format('woff2'); font-weight:normal; font-style:normal; font-dislpay:swap; } .fa-chevron-down:before {  content:"\f078"; }  .fa, .fab, .fad, .fal, .far, .fas {  -moz-osx-font-smoothing:grayscale;   -webkit-font-smoothing:antialiased;   display:inline-block;   font-style:normal;   font-variant:normal;   text-rendering:auto;   line-height:1; }  .fa, .fas {   font-family:"Font Awesome 5 Free";   font-weight:900; } .elementor-nav-menu--main > .elementor-nav-menu > .menu-item-has-children > a.elementor-item:after {   content:"\f078";   font-family:"Font Awesome 5 Free";   font-weight:900;   -moz-osx-font-smoothing:grayscale;   -webkit-font-smoothing:antialiased;   display:inline-block;   font-style:normal;   font-variant:normal;   text-rendering:auto;   line-height:1;   opacity:1 !important;   background:transparent !important;   position:relative !important;   left:unset !important;   margin-left:10px;   font-size:11px; }   .elementor-nav-menu--main > .elementor-nav-menu > .menu-item-has-children > a.elementor-item > .sub-arrow{   display:none; } .elementor-element-70df70cd img{   filter:brightness(0); } html:not(.jsload) iframe[title="Codegnan vijayawada"]{   background-image:url("https://codegnan.com/wp-content/w3-webp/uploads/2026/09/Vijayawada-location-map.pngw3.webp") !important;   background-repeat:no-repeat;   background-size:cover;   padding:20px; }  .home .elementor-element-f9aa755{  --align-self:flex-start !important; }  pre.ti-widget .ti-widget.ti-goog.ti-review-text-mode-readmore.ti-text-align-left {  opacity:1 !important;  height:1 !important; }   /* From staging environment */  .elementor-nav-menu--main > .elementor-nav-menu > .menu-item-has-children > a.elementor-item:after {   content:"\f078";   font-family:"Font Awesome 5 Free";   font-weight:900;   -moz-osx-font-smoothing:grayscale;   -webkit-font-smoothing:antialiased;   display:inline-block;   font-style:normal;   font-variant:normal;   text-rendering:auto;   line-height:1;   opacity:1 !important;   background:transparent !important;   position:relative !important;   left:unset !important;   margin-left:10px;   font-size:11px; }   .elementor-nav-menu--main > .elementor-nav-menu > .menu-item-has-children > a.elementor-item > .sub-arrow{   display:none; }  @media (min-width:1025px) {   /* Main dropdown */   .elementor-nav-menu--main   .elementor-nav-menu > li > ul.sub-menu {  width:max-content !important;  min-width:0 !important;  max-width:calc(100vw - 30px) !important;  box-sizing:border-box !important;  overflow:visible !important;   }   /* Main dropdown items */   .elementor-nav-menu--main   .elementor-nav-menu > li > ul.sub-menu > li {  width:auto !important;  min-width:0 !important;  box-sizing:border-box !important;   }   /* Main dropdown links */   .elementor-nav-menu--main   .elementor-nav-menu > li > ul.sub-menu > li > a {  display:flex !important;  align-items:center !important;  justify-content:space-between !important;  width:100% !important;  white-space:nowrap !important;  box-sizing:border-box !important;  gap:15px;   }   /* Nested dropdown */   .elementor-nav-menu--main   .elementor-nav-menu ul.sub-menu li ul.sub-menu {  width:max-content !important;  min-width:0 !important;  max-width:calc(100vw - 30px) !important;  position:absolute !important;  top:0 !important;  left:100% !important;  margin:0 !important;  box-sizing:border-box !important;  overflow:visible !important;   }   /* Nested dropdown links */   .elementor-nav-menu--main   .elementor-nav-menu ul.sub-menu li ul.sub-menu > li > a {  display:flex !important;  align-items:center !important;  width:100% !important;  white-space:nowrap !important;  box-sizing:border-box !important;   }   /* Immediate hover opening */   .elementor-nav-menu--main   li.menu-item-has-children:hover > ul.sub-menu,   .elementor-nav-menu--main   li.menu-item-has-children:focus-within > ul.sub-menu {  display:block !important;  visibility:visible !important;  opacity:1 !important;  pointer-events:auto !important;   } }</style></head>
<body class="home wp-singular page-template-default page page-id-23411 wp-custom-logo wp-embed-responsive wp-theme-hello-elementor wp-child-theme-hello-theme-child-master hello-elementor-default elementor-default elementor-kit-10 elementor-page elementor-page-23411">
<!-- Google Tag Manager (noscript) -->
<noscript>
<iframe data-bglz="1" height="0" src="https://www.googletagmanager.com/ns.html?id=GTM-MNVKG3TR" style="display:none;visibility:hidden" width="0"></iframe>
</noscript>
<!-- End Google Tag Manager (noscript) -->
<a class="skip-link screen-reader-text" href="#content">Skip to content</a>
<header class="elementor elementor-23385 elementor-location-header" data-elementor-id="23385" data-elementor-post-type="elementor_library" data-elementor-type="header">
<div class="elementor-element elementor-element-d4f7234 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="d4f7234">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-61d99fb e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="61d99fb">
<div class="elementor-element elementor-element-6cf34fe elementor-widget elementor-widget-theme-site-logo elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6cf34fe" data-widget_type="theme-site-logo.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="https://codegnan.com">
<img alt="Codegnan logo" class="attachment-full size-full wp-image-24909" fetchpriority="high" height="102" loading="eager" sizes="(max-width: 420px) 100vw, 420px" src="https://codegnan.com/wp-content/w3-webp/uploads/2023/05/Codegnan-New-Logo.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2023/05/Codegnan-New-Logo.pngw3.webp 420w, https://codegnan.com/wp-content/w3-webp/uploads/2023/05/Codegnan-New-Logo-300x73.pngw3.webp 300w" width="420"/> </a>
</div>
</div>
</div>
<div class="elementor-element elementor-element-8bd14e7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="8bd14e7">
<div class="elementor-element elementor-element-6151a58 elementor-nav-menu__align-center elementor-nav-menu--stretch elementor-nav-menu--dropdown-tablet elementor-nav-menu__text-align-aside elementor-nav-menu--toggle elementor-nav-menu--burger elementor-widget elementor-widget-nav-menu" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6151a58" data-settings='{"full_width":"stretch","submenu_icon":{"value":"&lt;i class=\"fas fa-chevron-down\" aria-hidden=\"true\"&gt;&lt;\/i&gt;","library":"fa-solid"},"layout":"horizontal","toggle":"burger"}' data-widget_type="nav-menu.default">
<div class="elementor-widget-container" data-bglz="1">
<nav aria-label="Menu" class="elementor-nav-menu--main elementor-nav-menu__container elementor-nav-menu--layout-horizontal e--pointer-none">
<ul class="elementor-nav-menu" id="menu-1-6151a58"><li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-has-children menu-item-36355"><a class="elementor-item" href="https://codegnan.com/job-accelerator-program/">Programs<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-53380"><a class="elementor-sub-item" href="https://codegnanedge.com/">Codegnan Edge</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-36357"><a class="elementor-sub-item" href="https://codegnan.com/intensive-pro/">Codegnan Intensive Pro</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-course menu-item-52386"><a class="elementor-sub-item" href="https://codegnan.com/courses/career-restart-full-stack-software-engineering-program/">Career Restart</a></li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-53539"><a class="elementor-sub-item" href="https://labs.codegnan.com/">Codegnan Lab</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-3462"><a class="elementor-item elementor-item-anchor" href="#">Courses<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-42476"><a class="elementor-sub-item elementor-item-anchor" href="#">Data Science with Agentic AI Course<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-course menu-item-51024"><a class="elementor-sub-item" href="https://codegnan.com/courses/data-science-with-agentic-ai-course-in-vijayawada/">Data Science with Agentic AI Course in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-course menu-item-51023"><a class="elementor-sub-item" href="https://codegnan.com/courses/data-science-with-agentic-ai-course-in-visakhapatnam/">Data Science with Agentic AI Course in Visakhapatnam</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-course menu-item-51022"><a class="elementor-sub-item" href="https://codegnan.com/courses/data-science-with-agentic-ai-course-in-hyderabad/">Data Science with Agentic AI Course in Hyderabad</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-27619"><a class="elementor-sub-item elementor-item-anchor" href="#">MERN Stack<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-27614"><a class="elementor-sub-item" href="https://codegnan.com/mern-stack-training-in-vijayawada/">MERN Stack Training Course in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-27615"><a class="elementor-sub-item" href="https://codegnan.com/mern-stack-training-in-hyderabad/">MERN Stack Training Course in Hyderabad</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-20790"><a class="elementor-sub-item elementor-item-anchor" href="#">Full Stack<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-20791"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-developer-course-in-vijayawada/">Full Stack Course in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-20803"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-developer-course-in-hyderabad/">Full Stack Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-27624"><a class="elementor-sub-item" href="https://codegnan.com/java-full-stack-course-in-visakhapatnam/">Full Stack Course in Visakhapatnam</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9503"><a class="elementor-sub-item elementor-item-anchor" href="#">Python<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-12218"><a class="elementor-sub-item" href="https://codegnan.com/python-training-course-in-hyderabad/">Python Training in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-8194"><a class="elementor-sub-item" href="https://codegnan.com/python-training-in-vijayawada/">Python Training in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-10062"><a class="elementor-sub-item elementor-item-anchor" href="#">Python Full Stack<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-8193"><a class="elementor-sub-item" href="https://codegnan.com/python-full-stack-developer-course-in-hyderabad/">Python Full Stack Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-10183"><a class="elementor-sub-item" href="https://codegnan.com/python-full-stack-training-course-in-vijayawada/">Python Full Stack Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-11798"><a class="elementor-sub-item elementor-item-anchor" href="#">Java<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-11799"><a class="elementor-sub-item" href="https://codegnan.com/core-java-training-course-in-hyderabad/">Java Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-12281"><a class="elementor-sub-item" href="https://codegnan.com/core-java-training-course-in-vijayawada/">Java Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9504"><a class="elementor-sub-item elementor-item-anchor" href="#">Java Full Stack<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9506"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-java-training-course-in-hyderabad/">Java Full Stack Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9507"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-java-training-course-in-vijayawada/">Java Full Stack Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9509"><a class="elementor-sub-item elementor-item-anchor" href="#">Data Science<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9510"><a class="elementor-sub-item" href="https://codegnan.com/data-science-course-training-in-hyderabad/">Data Science Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-23161"><a class="elementor-sub-item" href="https://codegnan.com/data-analytics-course-in-vijayawada/">Data Analytics Course in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9511"><a class="elementor-sub-item" href="https://codegnan.com/data-science-course-training-in-vijayawada/">Data Science Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9994"><a class="elementor-sub-item elementor-item-anchor" href="#">Machine Learning<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9513"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-course-training-in-hyderabad/">Machine Learning Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9996"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-training-in-vijayawada/">Machine Learning Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-15609"><a class="elementor-sub-item elementor-item-anchor" href="#">Software Testing<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-15911"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-training-course-in-hyderabad/">Software Testing Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-15611"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-training-course-in-vijayawada/">Software Testing Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9508"><a class="elementor-sub-item" href="https://codegnan.com/react-js-training-course-in-vijayawada/">React JS Training in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9515"><a class="elementor-sub-item" href="https://codegnan.com/data-structures-and-algorithms-training-in-vijayawada/">Data Structures Training in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9516"><a class="elementor-sub-item" href="https://codegnan.com/c-programming-course-training-in-vijayawada/">C Programming in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-13146"><a class="elementor-item elementor-item-anchor" href="#">Resources<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-39578"><a class="elementor-sub-item" href="https://codegnan.com/blogs/">Blogs</a></li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-13147"><a class="elementor-sub-item elementor-item-anchor" href="#">Syllabus<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13249"><a class="elementor-sub-item" href="https://codegnan.com/java-course-syllabus/">Java Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-14207"><a class="elementor-sub-item" href="https://codegnan.com/data-structures-and-algorithms-course-syllabus/">Data Structures Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13783"><a class="elementor-sub-item" href="https://codegnan.com/python-course-syllabus/">Python Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13782"><a class="elementor-sub-item" href="https://codegnan.com/react-js-course-syllabus/">React JS Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-15047"><a class="elementor-sub-item" href="https://codegnan.com/c-language-course-syllabus/">C Language Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13148"><a class="elementor-sub-item" href="https://codegnan.com/data-science-course-syllabus/">Data Science Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13806"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-java-developer-course-syllabus/">Java Full Stack Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-15962"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-course-syllabus/">Software Testing Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-17223"><a class="elementor-sub-item" href="https://codegnan.com/python-full-stack-developer-course-syllabus/">Python Full Stack Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-15791"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-course-syllabus/">Machine Learning Syllabus</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-16847"><a class="elementor-sub-item elementor-item-anchor" href="#">Project Ideas<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16849"><a class="elementor-sub-item" href="https://codegnan.com/java-projects/">Java Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16852"><a class="elementor-sub-item" href="https://codegnan.com/python-projects/">Python Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16851"><a class="elementor-sub-item" href="https://codegnan.com/react-js-projects/">React JS Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16850"><a class="elementor-sub-item" href="https://codegnan.com/c-programming-projects/">C Language Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21408"><a class="elementor-sub-item" href="https://codegnan.com/data-science-projects-for-beginners/">Data Science Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-17295"><a class="elementor-sub-item" href="https://codegnan.com/data-structure-and-algorithm-project-ideas/">Data Structure Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16848"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-projects/">Machine Learning Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-17847"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-projects/">Software Testing Projects</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-19974"><a class="elementor-sub-item elementor-item-anchor" href="#">Career Paths<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19977"><a class="elementor-sub-item" href="https://codegnan.com/java-career-paths/">Java Career Path</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19979"><a class="elementor-sub-item" href="https://codegnan.com/python-career-paths/">Python Career Path</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19976"><a class="elementor-sub-item" href="https://codegnan.com/data-science-career-paths/">Data Science Career Path</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19978"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-career-paths/">Software Testing Career Path</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19975"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-career-path/">Machine Learning Career Path</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-21425"><a class="elementor-sub-item elementor-item-anchor" href="#">Career Guide<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21426"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-python-full-stack-developer/">Become a Python Full Stack Developer</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21427"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-python-developer/">Become a Python Developer</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21428"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-java-developer/">Become a Java Developer</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21429"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-software-tester/">Become a Software Tester</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21430"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-java-full-stack-developer/">Become a Java Full Stack Developer</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-21410"><a class="elementor-sub-item elementor-item-anchor" href="#">Salary Report<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21411"><a class="elementor-sub-item" href="https://codegnan.com/java-developer-salary-in-bangalore/">Java Developer in Bangalore</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21412"><a class="elementor-sub-item" href="https://codegnan.com/python-developer-salary-in-bangalore/">Python Developer in Bangalore</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21413"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-engineer-salary-in-hyderabad/">Machine Learning in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21414"><a class="elementor-sub-item" href="https://codegnan.com/data-scientist-salary-in-hyderabad/">Data Scientist in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21415"><a class="elementor-sub-item" href="https://codegnan.com/software-tester-salary-in-hyderabad/">Software Tester in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21416"><a class="elementor-sub-item" href="https://codegnan.com/python-developer-salary-in-hyderabad/">Python Developer in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21417"><a class="elementor-sub-item" href="https://codegnan.com/java-developer-salary-in-hyderabad/">Java Developer in Hyderabad</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-21420"><a class="elementor-sub-item elementor-item-anchor" href="#">Interview Questions<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21423"><a class="elementor-sub-item" href="https://codegnan.com/java-interview-questions/">Java Interview Questions</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21422"><a class="elementor-sub-item" href="https://codegnan.com/python-interview-questions/">Python Interview Questions</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21421"><a class="elementor-sub-item" href="https://codegnan.com/data-science-interview-questions/">Data Science Interview Questions</a></li>
</ul>
</li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-6956"><a class="elementor-item" href="/about-us/">About<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-5953"><a class="elementor-sub-item" href="https://codegnan.com/our-team/">Team</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26727"><a class="elementor-sub-item" href="https://codegnan.com/faqs/">FAQs</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26146"><a class="elementor-sub-item" href="https://codegnan.com/gallery/">Gallery</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-52"><a class="elementor-sub-item" href="https://codegnan.com/internships/">Internships</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-7233"><a class="elementor-sub-item" href="https://codegnan.com/job-accelerator-program/">Job Accelerator Program</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9733"><a class="elementor-item elementor-item-anchor" href="#">Campuses<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26091"><a class="elementor-sub-item" href="https://codegnan.com/vijayawada-campus/">Vijayawada (Main Branch)</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-24874"><a class="elementor-sub-item" href="https://codegnan.com/visakhapatnam-campus/">Visakhapatnam</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26090"><a class="elementor-sub-item" href="https://codegnan.com/hyderabad/">Hyderabad</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26083"><a class="elementor-item" href="https://codegnan.com/contact-us/">Contact Us</a></li>
</ul> </nav>
<div aria-expanded="false" aria-label="Menu Toggle" class="elementor-menu-toggle" data-bglz="1" role="button" tabindex="0">
<i aria-hidden="true" class="elementor-menu-toggle__icon--open eicon-menu-bar" role="presentation"></i><i aria-hidden="true" class="elementor-menu-toggle__icon--close eicon-close" role="presentation"></i> </div>
<nav aria-hidden="true" class="elementor-nav-menu--dropdown elementor-nav-menu__container">
<ul class="elementor-nav-menu" id="menu-2-6151a58"><li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-has-children menu-item-36355"><a class="elementor-item" href="https://codegnan.com/job-accelerator-program/" tabindex="-1">Programs<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-53380"><a class="elementor-sub-item" href="https://codegnanedge.com/" tabindex="-1">Codegnan Edge</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-36357"><a class="elementor-sub-item" href="https://codegnan.com/intensive-pro/" tabindex="-1">Codegnan Intensive Pro</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-course menu-item-52386"><a class="elementor-sub-item" href="https://codegnan.com/courses/career-restart-full-stack-software-engineering-program/" tabindex="-1">Career Restart</a></li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-53539"><a class="elementor-sub-item" href="https://labs.codegnan.com/" tabindex="-1">Codegnan Lab</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-3462"><a class="elementor-item elementor-item-anchor" href="#" tabindex="-1">Courses<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-42476"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Data Science with Agentic AI Course<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-course menu-item-51024"><a class="elementor-sub-item" href="https://codegnan.com/courses/data-science-with-agentic-ai-course-in-vijayawada/" tabindex="-1">Data Science with Agentic AI Course in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-course menu-item-51023"><a class="elementor-sub-item" href="https://codegnan.com/courses/data-science-with-agentic-ai-course-in-visakhapatnam/" tabindex="-1">Data Science with Agentic AI Course in Visakhapatnam</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-course menu-item-51022"><a class="elementor-sub-item" href="https://codegnan.com/courses/data-science-with-agentic-ai-course-in-hyderabad/" tabindex="-1">Data Science with Agentic AI Course in Hyderabad</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-27619"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">MERN Stack<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-27614"><a class="elementor-sub-item" href="https://codegnan.com/mern-stack-training-in-vijayawada/" tabindex="-1">MERN Stack Training Course in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-27615"><a class="elementor-sub-item" href="https://codegnan.com/mern-stack-training-in-hyderabad/" tabindex="-1">MERN Stack Training Course in Hyderabad</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-20790"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Full Stack<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-20791"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-developer-course-in-vijayawada/" tabindex="-1">Full Stack Course in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-20803"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-developer-course-in-hyderabad/" tabindex="-1">Full Stack Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-27624"><a class="elementor-sub-item" href="https://codegnan.com/java-full-stack-course-in-visakhapatnam/" tabindex="-1">Full Stack Course in Visakhapatnam</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9503"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Python<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-12218"><a class="elementor-sub-item" href="https://codegnan.com/python-training-course-in-hyderabad/" tabindex="-1">Python Training in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-8194"><a class="elementor-sub-item" href="https://codegnan.com/python-training-in-vijayawada/" tabindex="-1">Python Training in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-10062"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Python Full Stack<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-8193"><a class="elementor-sub-item" href="https://codegnan.com/python-full-stack-developer-course-in-hyderabad/" tabindex="-1">Python Full Stack Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-10183"><a class="elementor-sub-item" href="https://codegnan.com/python-full-stack-training-course-in-vijayawada/" tabindex="-1">Python Full Stack Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-11798"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Java<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-11799"><a class="elementor-sub-item" href="https://codegnan.com/core-java-training-course-in-hyderabad/" tabindex="-1">Java Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-12281"><a class="elementor-sub-item" href="https://codegnan.com/core-java-training-course-in-vijayawada/" tabindex="-1">Java Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9504"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Java Full Stack<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9506"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-java-training-course-in-hyderabad/" tabindex="-1">Java Full Stack Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9507"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-java-training-course-in-vijayawada/" tabindex="-1">Java Full Stack Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9509"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Data Science<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9510"><a class="elementor-sub-item" href="https://codegnan.com/data-science-course-training-in-hyderabad/" tabindex="-1">Data Science Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-23161"><a class="elementor-sub-item" href="https://codegnan.com/data-analytics-course-in-vijayawada/" tabindex="-1">Data Analytics Course in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9511"><a class="elementor-sub-item" href="https://codegnan.com/data-science-course-training-in-vijayawada/" tabindex="-1">Data Science Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9994"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Machine Learning<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9513"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-course-training-in-hyderabad/" tabindex="-1">Machine Learning Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9996"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-training-in-vijayawada/" tabindex="-1">Machine Learning Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-15609"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Software Testing<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-15911"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-training-course-in-hyderabad/" tabindex="-1">Software Testing Course in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-15611"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-training-course-in-vijayawada/" tabindex="-1">Software Testing Course in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9508"><a class="elementor-sub-item" href="https://codegnan.com/react-js-training-course-in-vijayawada/" tabindex="-1">React JS Training in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9515"><a class="elementor-sub-item" href="https://codegnan.com/data-structures-and-algorithms-training-in-vijayawada/" tabindex="-1">Data Structures Training in Vijayawada</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-9516"><a class="elementor-sub-item" href="https://codegnan.com/c-programming-course-training-in-vijayawada/" tabindex="-1">C Programming in Vijayawada</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-13146"><a class="elementor-item elementor-item-anchor" href="#" tabindex="-1">Resources<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-39578"><a class="elementor-sub-item" href="https://codegnan.com/blogs/" tabindex="-1">Blogs</a></li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-13147"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Syllabus<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13249"><a class="elementor-sub-item" href="https://codegnan.com/java-course-syllabus/" tabindex="-1">Java Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-14207"><a class="elementor-sub-item" href="https://codegnan.com/data-structures-and-algorithms-course-syllabus/" tabindex="-1">Data Structures Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13783"><a class="elementor-sub-item" href="https://codegnan.com/python-course-syllabus/" tabindex="-1">Python Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13782"><a class="elementor-sub-item" href="https://codegnan.com/react-js-course-syllabus/" tabindex="-1">React JS Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-15047"><a class="elementor-sub-item" href="https://codegnan.com/c-language-course-syllabus/" tabindex="-1">C Language Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13148"><a class="elementor-sub-item" href="https://codegnan.com/data-science-course-syllabus/" tabindex="-1">Data Science Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-13806"><a class="elementor-sub-item" href="https://codegnan.com/full-stack-java-developer-course-syllabus/" tabindex="-1">Java Full Stack Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-15962"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-course-syllabus/" tabindex="-1">Software Testing Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-17223"><a class="elementor-sub-item" href="https://codegnan.com/python-full-stack-developer-course-syllabus/" tabindex="-1">Python Full Stack Syllabus</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-15791"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-course-syllabus/" tabindex="-1">Machine Learning Syllabus</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-16847"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Project Ideas<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16849"><a class="elementor-sub-item" href="https://codegnan.com/java-projects/" tabindex="-1">Java Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16852"><a class="elementor-sub-item" href="https://codegnan.com/python-projects/" tabindex="-1">Python Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16851"><a class="elementor-sub-item" href="https://codegnan.com/react-js-projects/" tabindex="-1">React JS Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16850"><a class="elementor-sub-item" href="https://codegnan.com/c-programming-projects/" tabindex="-1">C Language Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21408"><a class="elementor-sub-item" href="https://codegnan.com/data-science-projects-for-beginners/" tabindex="-1">Data Science Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-17295"><a class="elementor-sub-item" href="https://codegnan.com/data-structure-and-algorithm-project-ideas/" tabindex="-1">Data Structure Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-16848"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-projects/" tabindex="-1">Machine Learning Projects</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-17847"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-projects/" tabindex="-1">Software Testing Projects</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-19974"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Career Paths<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19977"><a class="elementor-sub-item" href="https://codegnan.com/java-career-paths/" tabindex="-1">Java Career Path</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19979"><a class="elementor-sub-item" href="https://codegnan.com/python-career-paths/" tabindex="-1">Python Career Path</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19976"><a class="elementor-sub-item" href="https://codegnan.com/data-science-career-paths/" tabindex="-1">Data Science Career Path</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19978"><a class="elementor-sub-item" href="https://codegnan.com/software-testing-career-paths/" tabindex="-1">Software Testing Career Path</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-19975"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-career-path/" tabindex="-1">Machine Learning Career Path</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-21425"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Career Guide<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21426"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-python-full-stack-developer/" tabindex="-1">Become a Python Full Stack Developer</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21427"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-python-developer/" tabindex="-1">Become a Python Developer</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21428"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-java-developer/" tabindex="-1">Become a Java Developer</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21429"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-software-tester/" tabindex="-1">Become a Software Tester</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21430"><a class="elementor-sub-item" href="https://codegnan.com/how-to-become-a-java-full-stack-developer/" tabindex="-1">Become a Java Full Stack Developer</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-21410"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Salary Report<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21411"><a class="elementor-sub-item" href="https://codegnan.com/java-developer-salary-in-bangalore/" tabindex="-1">Java Developer in Bangalore</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21412"><a class="elementor-sub-item" href="https://codegnan.com/python-developer-salary-in-bangalore/" tabindex="-1">Python Developer in Bangalore</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21413"><a class="elementor-sub-item" href="https://codegnan.com/machine-learning-engineer-salary-in-hyderabad/" tabindex="-1">Machine Learning in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21414"><a class="elementor-sub-item" href="https://codegnan.com/data-scientist-salary-in-hyderabad/" tabindex="-1">Data Scientist in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21415"><a class="elementor-sub-item" href="https://codegnan.com/software-tester-salary-in-hyderabad/" tabindex="-1">Software Tester in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21416"><a class="elementor-sub-item" href="https://codegnan.com/python-developer-salary-in-hyderabad/" tabindex="-1">Python Developer in Hyderabad</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21417"><a class="elementor-sub-item" href="https://codegnan.com/java-developer-salary-in-hyderabad/" tabindex="-1">Java Developer in Hyderabad</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-21420"><a class="elementor-sub-item elementor-item-anchor" href="#" tabindex="-1">Interview Questions<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21423"><a class="elementor-sub-item" href="https://codegnan.com/java-interview-questions/" tabindex="-1">Java Interview Questions</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21422"><a class="elementor-sub-item" href="https://codegnan.com/python-interview-questions/" tabindex="-1">Python Interview Questions</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-post menu-item-21421"><a class="elementor-sub-item" href="https://codegnan.com/data-science-interview-questions/" tabindex="-1">Data Science Interview Questions</a></li>
</ul>
</li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-6956"><a class="elementor-item" href="/about-us/" tabindex="-1">About<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-5953"><a class="elementor-sub-item" href="https://codegnan.com/our-team/" tabindex="-1">Team</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26727"><a class="elementor-sub-item" href="https://codegnan.com/faqs/" tabindex="-1">FAQs</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26146"><a class="elementor-sub-item" href="https://codegnan.com/gallery/" tabindex="-1">Gallery</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-52"><a class="elementor-sub-item" href="https://codegnan.com/internships/" tabindex="-1">Internships</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-7233"><a class="elementor-sub-item" href="https://codegnan.com/job-accelerator-program/" tabindex="-1">Job Accelerator Program</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-custom menu-item-object-custom menu-item-has-children menu-item-9733"><a class="elementor-item elementor-item-anchor" href="#" tabindex="-1">Campuses<span class="sub-arrow"><i aria-hidden="true" class="fas fa-chevron-down"></i></span></a>
<ul class="sub-menu elementor-nav-menu--dropdown">
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26091"><a class="elementor-sub-item" href="https://codegnan.com/vijayawada-campus/" tabindex="-1">Vijayawada (Main Branch)</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-24874"><a class="elementor-sub-item" href="https://codegnan.com/visakhapatnam-campus/" tabindex="-1">Visakhapatnam</a></li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26090"><a class="elementor-sub-item" href="https://codegnan.com/hyderabad/" tabindex="-1">Hyderabad</a></li>
</ul>
</li>
<li class="menu-item menu-item-type-post_type menu-item-object-page menu-item-26083"><a class="elementor-item" href="https://codegnan.com/contact-us/" tabindex="-1">Contact Us</a></li>
</ul> </nav>
</div>
</div>
</div>
<div class="elementor-element elementor-element-65a5371 e-con-full elementor-hidden-mobile elementor-hidden-tablet e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="65a5371">
<div class="elementor-element elementor-element-9834773 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9834773" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://codegnan.com/free-demo-class/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Free Demo Class</span>
</span>
</a>
</div>
</div>
</div>
<div class="elementor-element elementor-element-96a4531 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="96a4531" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://placements.codegnan.com/login">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Login</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</header>
<main class="site-main post-23411 page type-page status-publish has-post-thumbnail hentry" id="content">
<div class="page-content" data-bglz="1">
<div class="elementor elementor-23411" data-bglz="1" data-elementor-id="23411" data-elementor-post-type="page" data-elementor-type="wp-page">
<div class="elementor-element elementor-element-ba1cc9d e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ba1cc9d" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-39e5635 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="39e5635">
<div class="elementor-element elementor-element-3a5e371 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3a5e371">
<div class="elementor-element elementor-element-cc4a03b e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="cc4a03b">
<div class="elementor-element elementor-element-aaa41c5 elementor-position-left elementor-vertical-align-bottom elementor-position-left elementor-vertical-align-middle elementor-widget elementor-widget-image-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="aaa41c5" data-widget_type="image-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-image-box-wrapper" data-bglz="1"><figure class="elementor-image-box-img"><img alt="Codegnan students" class="attachment-full size-full wp-image-29750" decoding="async" height="123" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/04/students.pngw3.webp" width="291"/></figure><div class="elementor-image-box-content" data-bglz="1"><h3 class="elementor-image-box-title">4.5K+ Happy Students</h3></div></div> </div>
</div>
<div class="elementor-element elementor-element-8730f05 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="8730f05" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-40cd313 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="40cd313" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<a href="/job-accelerator-program">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-arrow-right"></i> </span>
<span class="elementor-icon-list-text">New course ‘JAP’ know more</span>
</a>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-a6229d2 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a6229d2" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Know More</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-de5c755 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="de5c755" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h1 class="elementor-heading-title elementor-size-default">Where <span>Talent <br/> Meets </span>Opportunity </h1> </div>
</div>
<div class="elementor-element elementor-element-f9aa755 elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f9aa755" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"><link data-css="1" data-no-defer="1" data-no-minify="1" data-no-optimize="1" data-noptimize="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/trustindex-google-widgetmob.css" media="all" rel="stylesheet"/><div class="ti-widget ti-goog ti-review-text-mode-readmore ti-text-align-left" data-bglz="1" data-close-locale="Close" data-css-url="https://codegnan.com/wp-content/uploads/trustindex-google-widget.css?1797001545" data-css-version="2" data-language="en" data-layout-category="button" data-layout-id="109" data-no-translation="true" data-pid="wp-widget" data-plugin-version="15.1" data-set-id="drop-shadow" data-size="1" data-time-locale="%d %s ago|today|day|days|week|weeks|month|months|year|years" style="opacity: 1;height: 1px !important;overflow: hidden !important"> <div class="ti-widget-container" data-bglz="1"> <a class="ti-header ti-header-grid source-Google" href="https://admin.trustindex.io/api/googleReview?place-id=ChIJrf8wpFH7NToRSzBbct5e7eY" rel="noopener nofollow" role="button" target="_blank"> <div class="ti-fade-container" data-bglz="1"> <div class="ti-mob-row" data-bglz="1"> <img alt="Google" class="ti-platform-icon skip-lazy" decoding="async" height="20" loading="lazy" src="https://cdn.trustindex.io/assets/platform/Google/icon.svg" width="20"/> <div class="ti-mob-row" data-bglz="1"> <span class="nowrap"><strong>4.8</strong></span> </div> <span class="ti-stars"><img alt="Google star 1" class="ti-star skip-lazy" decoding="async" height="17" loading="lazy" src="https://cdn.trustindex.io/assets/platform/Google/star/f.svg" width="17"/><img alt="Google star 2" class="ti-star skip-lazy" decoding="async" height="17" loading="lazy" src="https://cdn.trustindex.io/assets/platform/Google/star/f.svg" width="17"/><img alt="Google star 3" class="ti-star skip-lazy" decoding="async" height="17" loading="lazy" src="https://cdn.trustindex.io/assets/platform/Google/star/f.svg" width="17"/><img alt="Google star 4" class="ti-star skip-lazy" decoding="async" height="17" loading="lazy" src="https://cdn.trustindex.io/assets/platform/Google/star/f.svg" width="17"/><img alt="Google star 5" class="ti-star skip-lazy" decoding="async" height="17" loading="lazy" src="https://cdn.trustindex.io/assets/platform/Google/star/f.svg" width="17"/></span> </div> <div class="ti-mob-row" data-bglz="1"> <span class="nowrap"><strong>2932 reviews</strong></span> </div> </div> </a> </div> </div> <pre class="ti-hidden-markup" hidden="" style="display: none"><script type="lazyJs">
(function () { if (window.tiLoaderFallback) { return; } window.tiLoaderFallback = true; function tiLoadLoader() { if (window.TrustindexWidget || document.querySelector('script[src*="https://cdn.trustindex.io/loader.js"]')) { return; } let script = document.createElement("script"); script.async = true; script.src = "https://cdn.trustindex.io/loader.js"; script.setAttribute("data-ccm-injected", "1"); document.head.appendChild(script); } if ("loading" === document.w3readyState) { document.addEventListener("DOMContentLoaded", tiLoadLoader); } else { tiLoadLoader(); } })();
</script>
</pre></div>
</div>
</div>
<div class="elementor-element elementor-element-a1d6580 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a1d6580" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7d53d97c68685d5cdddaf13ed188f77e.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='24'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="24"/> </span>
<span class="elementor-icon-list-text">Placement-based Training </span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/4f9c2854d82f316b6dbcbebc680b9b1e.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='24'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="24"/> </span>
<span class="elementor-icon-list-text">Hands-on experience </span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7f4ee65817f69a84834cd1f1358fa979.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='28'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="28"/> </span>
<span class="elementor-icon-list-text">Certification</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-ba2f7ed e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ba2f7ed">
<div class="elementor-element elementor-element-8f6325d elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8f6325d" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="/intensive-pro/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Intensive Pro</span>
</span>
</a>
</div>
</div>
</div>
<div class="elementor-element elementor-element-3adcc41 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3adcc41" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="/job-accelerator-program/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Explore Program</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-8e74e56 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="8e74e56">
<div class="elementor-element elementor-element-8d19c6d elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8d19c6d" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan students placed" class="attachment-full size-full wp-image-39493" decoding="async" height="404" loading="lazy" sizes="(max-width: 919px) 100vw, 919px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/05/codegnan-students-placed.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/05/codegnan-students-placed.pngw3.webp 919w, https://codegnan.com/wp-content/w3-webp/uploads/2026/05/codegnan-students-placed-300x132.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/05/codegnan-students-placed-768x338.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/05/codegnan-students-placed-595xh.pngw3.webp 595w" width="919"/> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-442423b e-con-full e-grid e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="442423b">
<div class="elementor-element elementor-element-676de91 elementor-widget elementor-widget-counter" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="676de91" data-widget_type="counter.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-counter" data-bglz="1">
<div class="elementor-counter-title" data-bglz="1">Students Placed</div> <div class="elementor-counter-number-wrapper" data-bglz="1">
<span class="elementor-counter-number-prefix"></span>
<span class="elementor-counter-number" data-delimiter="," data-duration="2000" data-from-value="0" data-to-value="0">0</span>
<span class="elementor-counter-number-suffix">+</span>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-653644e elementor-widget elementor-widget-counter" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="653644e" data-widget_type="counter.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-counter" data-bglz="1">
<div class="elementor-counter-title" data-bglz="1">Hiring Partners</div> <div class="elementor-counter-number-wrapper" data-bglz="1">
<span class="elementor-counter-number-prefix"></span>
<span class="elementor-counter-number" data-delimiter="," data-duration="2000" data-from-value="0" data-to-value="850">0</span>
<span class="elementor-counter-number-suffix">+</span>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-af0a9f7 elementor-widget elementor-widget-counter" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="af0a9f7" data-widget_type="counter.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-counter" data-bglz="1">
<div class="elementor-counter-title" data-bglz="1">Student Ratings</div> <div class="elementor-counter-number-wrapper" data-bglz="1">
<span class="elementor-counter-number-prefix"></span>
<span class="elementor-counter-number" data-delimiter="," data-duration="" data-from-value="0" data-to-value="4.8">0</span>
<span class="elementor-counter-number-suffix">/5</span>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-457ba6f elementor-widget elementor-widget-counter" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="457ba6f" data-widget_type="counter.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-counter" data-bglz="1">
<div class="elementor-counter-title" data-bglz="1">Drives Conducted</div> <div class="elementor-counter-number-wrapper" data-bglz="1">
<span class="elementor-counter-number-prefix"></span>
<span class="elementor-counter-number" data-delimiter="," data-duration="2000" data-from-value="0" data-to-value="1900">0</span>
<span class="elementor-counter-number-suffix">+</span>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-cebdcf4 elementor-widget elementor-widget-counter" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="cebdcf4" data-widget_type="counter.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-counter" data-bglz="1">
<div class="elementor-counter-title" data-bglz="1">Average Package</div> <div class="elementor-counter-number-wrapper" data-bglz="1">
<span class="elementor-counter-number-prefix"></span>
<span class="elementor-counter-number" data-delimiter="," data-duration="" data-from-value="0" data-to-value="3">0</span>
<span class="elementor-counter-number-suffix">LPA</span>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-8986d5c elementor-widget elementor-widget-counter" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8986d5c" data-widget_type="counter.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-counter" data-bglz="1">
<div class="elementor-counter-title" data-bglz="1">Highest Package</div> <div class="elementor-counter-number-wrapper" data-bglz="1">
<span class="elementor-counter-number-prefix"></span>
<span class="elementor-counter-number" data-delimiter="," data-duration="" data-from-value="0" data-to-value="25">0</span>
<span class="elementor-counter-number-suffix">LPA</span>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-0811275 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="0811275">
<div class="elementor-element elementor-element-f2c085b elementor-widget elementor-widget-image-carousel" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f2c085b" data-settings='{"slides_to_show":"8","navigation":"none","slides_to_show_mobile":"2","slides_to_show_tablet":"5","autoplay":"yes","pause_on_hover":"yes","pause_on_interaction":"yes","autoplay_speed":5000,"infinite":"yes","speed":500}' data-widget_type="image-carousel.default">
<div class="elementor-widget-container" data-bglz="1">
<div aria-label="Image Carousel" aria-roledescription="carousel" class="elementor-image-carousel-wrapper swiper" data-bglz="1" dir="ltr" role="region">
<div aria-live="off" class="elementor-image-carousel swiper-wrapper" data-bglz="1">
<div aria-label="1 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="Capgemini" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company.png" width="100"/></figure></div><div aria-label="2 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="Tech Mahindra logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-1.png" width="100"/></figure></div><div aria-label="3 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="tcs" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-2.png" width="100"/></figure></div><div aria-label="4 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="amazon - logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-3.png" width="100"/></figure></div><div aria-label="5 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="accenture-logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-8.png" width="100"/></figure></div><div aria-label="6 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="cognizant-logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-9.png" width="100"/></figure></div><div aria-label="7 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="temenos-logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-10.png" width="100"/></figure></div><div aria-label="8 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="HCL - logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-11.png" width="100"/></figure></div> </div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-b4d0348 e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b4d0348">
<div class="elementor-element elementor-element-0b02f2c elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="0b02f2c" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"> <div class="elementor elementor-28416" data-bglz="1" data-elementor-id="28416" data-elementor-post-type="elementor_library" data-elementor-type="container">
<div class="elementor-element elementor-element-479721a2 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="479721a2" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-66c99fc3 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="66c99fc3" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Job Acceleration Program</h2> </div>
</div>
<div class="elementor-element elementor-element-6567ada9 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6567ada9" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"> Ready to start your Success Story?</h2> </div>
</div>
<div class="elementor-element elementor-element-4e664f17 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4e664f17">
<div class="elementor-element elementor-element-4a5bbe30 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4a5bbe30" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-306f902a e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="306f902a" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-a171543 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a171543" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Codegnan <br/> Intensive Pro</h2> </div>
</div>
<div class="elementor-element elementor-element-4dbc8ca6 elementor-absolute e-transform elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4dbc8ca6" data-settings='{"_position":"absolute","_transform_scaleX_effect":{"unit":"px","size":"","sizes":[]},"_transform_scaleX_effect_tablet":{"unit":"px","size":"","sizes":[]},"_transform_scaleX_effect_mobile":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect_tablet":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect_mobile":{"unit":"px","size":"","sizes":[]}}' data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Screenshot illustrating a technical concept or student dashboard on the Codegnan platform" class="attachment-full size-full wp-image-24034" decoding="async" height="248" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/image-38-1.pngw3.webp" width="171"/> </div>
</div>
<div class="elementor-element elementor-element-2a65bccb e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2a65bccb">
<div class="elementor-element elementor-element-7c56b0b6 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7c56b0b6" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">Any  Branch or Degree</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-242e15e8 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="242e15e8" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">Final Year Students </span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-6ddd7d47 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6ddd7d47" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">Graduates</span>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-4b7b3e26 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4b7b3e26" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">A Proven Program for  securing Software Jobs</h2> </div>
</div>
<div class="elementor-element elementor-element-2d23f52f e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2d23f52f">
<div class="elementor-element elementor-element-68698c3b elementor-position-inline-start elementor-view-default elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="68698c3b" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/18237da75ecd31e4af5e4534364131cb.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Batch Starts						</span>
</h3>
<p class="elementor-icon-box-description">
						Starts Soon					</p>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-fdf1fbd elementor-position-inline-start elementor-view-default elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="fdf1fbd" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/9c6a0b15f766443aaeb3b04663828858.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Limited Seats						</span>
</h3>
<p class="elementor-icon-box-description">
						Available					</p>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-6b4accf6 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6b4accf6" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
<div class="elementor-element elementor-element-47e03b40 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="47e03b40" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<p class="elementor-heading-title elementor-size-default"><a href="https://codegnan.com/intensive-pro/">Know more</a></p> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-27f68ab6 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="27f68ab6" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-2f2036c7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2f2036c7" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-7129681c elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7129681c" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Codegnan <br/> Edge</h2> </div>
</div>
<div class="elementor-element elementor-element-3c246730 elementor-absolute e-transform elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3c246730" data-settings='{"_position":"absolute","_transform_scaleX_effect":{"unit":"px","size":"","sizes":[]},"_transform_scaleX_effect_tablet":{"unit":"px","size":"","sizes":[]},"_transform_scaleX_effect_mobile":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect_tablet":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect_mobile":{"unit":"px","size":"","sizes":[]}}' data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan LaunchPad feature image" class="attachment-full size-full wp-image-23578" decoding="async" height="245" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/image-42-2.pngw3.webp" width="192"/> </div>
</div>
<div class="elementor-element elementor-element-4c3d36cd e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4c3d36cd">
<div class="elementor-element elementor-element-2a510eb2 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2a510eb2" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">B.Tech Students</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-386e45bc elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="386e45bc" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">1st/2nd/3rd Year</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-3d9d289f elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3d9d289f" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">Post-12th</span>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-55f047bc elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="55f047bc" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Learn like top IITians and achieve Software Jobs </h2> </div>
</div>
<div class="elementor-element elementor-element-3d902498 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3d902498">
<div class="elementor-element elementor-element-74e52411 elementor-position-inline-start elementor-view-default elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="74e52411" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/18237da75ecd31e4af5e4534364131cb.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Batch Starts						</span>
</h3>
<p class="elementor-icon-box-description">
						Starts Soon					</p>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-222c0f98 elementor-position-inline-start elementor-view-default elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="222c0f98" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/9c6a0b15f766443aaeb3b04663828858.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Limited Seats						</span>
</h3>
<p class="elementor-icon-box-description">
						Available					</p>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-7f3fbcbe elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7f3fbcbe" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
<div class="elementor-element elementor-element-d3f61bf elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d3f61bf" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<p class="elementor-heading-title elementor-size-default"><a href="https://codegnanedge.com/" target="_blank">Know more</a></p> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-ccd5967 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ccd5967" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-0b021d7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="0b021d7" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-fcd7e4b elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="fcd7e4b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Career<br/> Restart</h2> </div>
</div>
<div class="elementor-element elementor-element-3f70930 elementor-absolute e-transform elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3f70930" data-settings='{"_position":"absolute","_transform_scaleX_effect":{"unit":"px","size":"","sizes":[]},"_transform_scaleX_effect_tablet":{"unit":"px","size":"","sizes":[]},"_transform_scaleX_effect_mobile":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect_tablet":{"unit":"px","size":"","sizes":[]},"_transform_scaleY_effect_mobile":{"unit":"px","size":"","sizes":[]}}' data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan career upgrade program" class="attachment-full size-full wp-image-24035" decoding="async" height="254" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/image-41-1.pngw3.webp" width="203"/> </div>
</div>
<div class="elementor-element elementor-element-6ba9e73 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="6ba9e73">
<div class="elementor-element elementor-element-928dc06 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="928dc06" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">Career Break Professionals</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-d40cd5a elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d40cd5a" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">Working Professionals</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-f55e72e elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f55e72e" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-circle"></i> </span>
<span class="elementor-icon-list-text">Aspiring Full Stack Developers</span>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-308836a elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="308836a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Upskill. Transition Into High-Paying Tech Roles.</h2> </div>
</div>
<div class="elementor-element elementor-element-ad93588 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ad93588">
<div class="elementor-element elementor-element-0482622 elementor-position-inline-start elementor-view-default elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="0482622" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/18237da75ecd31e4af5e4534364131cb.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Batch Starts						</span>
</h3>
<p class="elementor-icon-box-description">
						Starts Soon					</p>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-1998e3e elementor-position-inline-start elementor-view-default elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1998e3e" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/9c6a0b15f766443aaeb3b04663828858.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Limited Seats						</span>
</h3>
<p class="elementor-icon-box-description">
						Available					</p>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-fe3e340 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="fe3e340" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
<div class="elementor-element elementor-element-f42b30a elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f42b30a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<p class="elementor-heading-title elementor-size-default"><a href="https://codegnan.com/courses/career-restart-full-stack-software-engineering-program/">Know more</a></p> </div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-e5cb085 elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e5cb085" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"> <div class="elementor elementor-35250" data-bglz="1" data-elementor-id="35250" data-elementor-post-type="elementor_library" data-elementor-type="container">
<div class="elementor-element elementor-element-f1f485f e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f1f485f">
<div class="elementor-element elementor-element-1564d855 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1564d855" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Why Codegnan?</span> </div>
</div>
<div class="elementor-element elementor-element-10bfce0e elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="10bfce0e" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Recognized by India’s Leading Tech &amp; Skill Organizations</h2> </div>
</div>
<div class="elementor-element elementor-element-7b2a2d8 elementor-widget__width-initial elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7b2a2d8" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p><i><span style="font-weight: 400;">Building a strong ecosystem of skilled professionals shaping the future of technology.</span></i></p> </div>
</div>
<div class="elementor-element elementor-element-41ed7dea elementor-widget elementor-widget-image-carousel" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="41ed7dea" data-settings='{"slides_to_show":"4","navigation":"none","image_spacing_custom":{"unit":"px","size":0,"sizes":[]},"autoplay":"yes","pause_on_hover":"yes","pause_on_interaction":"yes","autoplay_speed":5000,"infinite":"yes","speed":500,"image_spacing_custom_tablet":{"unit":"px","size":"","sizes":[]},"image_spacing_custom_mobile":{"unit":"px","size":"","sizes":[]}}' data-widget_type="image-carousel.default">
<div class="elementor-widget-container" data-bglz="1">
<div aria-label="Image Carousel" aria-roledescription="carousel" class="elementor-image-carousel-wrapper swiper" data-bglz="1" dir="ltr" role="region">
<div aria-live="off" class="elementor-image-carousel swiper-wrapper" data-bglz="1">
<div aria-label="1 of 4" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="Ministry of Commerce and Industry" class="swiper-slide-image" decoding="async" height="57" loading="lazy" src="https://codegnan.com/wp-content/uploads/2024/03/ministry-commerce-industry-logo.pngw3_.webp" width="354"/></figure></div><div aria-label="2 of 4" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="NSDC" class="swiper-slide-image" decoding="async" height="57" loading="lazy" src="https://codegnan.com/wp-content/uploads/2024/03/nsdc-logo.pngw3_.webp" width="241"/></figure></div><div aria-label="3 of 4" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="NASSCOM - logo" class="swiper-slide-image" decoding="async" height="57" loading="lazy" src="https://codegnan.com/wp-content/uploads/2024/03/nasscom-logo.pngw3_.webp" width="241"/></figure></div><div aria-label="4 of 4" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="startupindia-logo." class="swiper-slide-image" decoding="async" height="57" loading="lazy" src="https://codegnan.com/wp-content/uploads/2024/03/startupindia-logo.pngw3_.webp" width="259"/></figure></div> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-2898d4 elementor-align-center elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2898d4" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-phone-alt"></i> </span>
<span class="elementor-button-text">Request Call</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-c1431c8 elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c1431c8" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"> <div class="elementor elementor-25729" data-bglz="1" data-elementor-id="25729" data-elementor-post-type="elementor_library" data-elementor-type="container">
<div class="elementor-element elementor-element-5bdacfe0 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="5bdacfe0" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-5a18fb25 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5a18fb25" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Student Reviews</h2> </div>
</div>
<div class="elementor-element elementor-element-5cb562ed elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5cb562ed" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Students' Success, Our Pride</h2> </div>
</div>
<div class="elementor-element elementor-element-2e5f57a4 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2e5f57a4" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Feedback from those who made it</p> </div>
</div>
<div class="elementor-element elementor-element-5e3d1ab4 elementor-widget__width-inherit elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5e3d1ab4" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1">[student_slider1]</div>
</div>
</div>
<div class="elementor-element elementor-element-7e1cacd elementor-pagination-type-bullets elementor-pagination-position-outside elementor-widget elementor-widget-n-carousel" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7e1cacd" data-settings='{"carousel_items":[{"slide_title":"Slide #1","_id":"431e4fa"},{"slide_title":"Slide #1","_id":"155d953"},{"slide_title":"Slide #1","_id":"11cab50"},{"slide_title":"Slide #1","_id":"827ea6a"},{"slide_title":"Slide #1","_id":"e1114f5"},{"slide_title":"Slide #1","_id":"428d8d1"},{"slide_title":"Slide #1","_id":"cf008d4"},{"slide_title":"Slide #1","_id":"68254d6"}],"slides_to_show":"3","slides_to_show_tablet":"2","slides_to_show_mobile":"1","autoplay":"yes","autoplay_speed":5000,"pause_on_hover":"yes","pause_on_interaction":"yes","infinite":"yes","speed":500,"offset_sides":"none","pagination":"bullets","image_spacing_custom":{"unit":"px","size":10,"sizes":[]},"image_spacing_custom_tablet":{"unit":"px","size":"","sizes":[]},"image_spacing_custom_mobile":{"unit":"px","size":"","sizes":[]}}' data-widget_type="nested-carousel.default">
<div class="elementor-widget-container" data-bglz="1">
<div aria-label="Carousel" aria-roledescription="carousel" class="e-n-carousel swiper" data-bglz="1" dir="ltr" role="region">
<div aria-live="off" class="swiper-wrapper" data-bglz="1">
<div aria-label="1 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" data-slide="1" role="group">
<div class="elementor-element elementor-element-b05b80a e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b05b80a" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-ad4d3b8 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ad4d3b8">
<div class="elementor-element elementor-element-04a9721 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="04a9721" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-016278a elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="016278a" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-a8f618a elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a8f618a" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-c78c154 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c78c154" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-a736970 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a736970" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-f662c62 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f662c62" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>I am truly thankful to Codegnan IT Solutions for granting me the chance to intern with their wonderful organization. This experience has been a fantastic journey of growth and learning for me as a student, and it wouldn’t have been possible without their valuable guidance and mentorship. I am a ML student here, the course curriculum is well made with theoretical and practical knowledge. Great staff who guide you with all possibilities by clarifying your doubts.</p> </div>
</div>
<div class="elementor-element elementor-element-60352db elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="60352db" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h4 class="elementor-heading-title elementor-size-default">Poojitha Reddy</h4> </div>
</div>
</div>
</div>
</div>
<div aria-label="2 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" data-slide="2" role="group">
<div class="elementor-element elementor-element-a50178e e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="a50178e" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-a77caa3 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="a77caa3">
<div class="elementor-element elementor-element-72961cd elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="72961cd" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-b5962e0 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b5962e0" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-af7bbd1 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="af7bbd1" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-810e2b2 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="810e2b2" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-0d8b5b8 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="0d8b5b8" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-0dff26f elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="0dff26f" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>I had a really good experience learning with Codegnan, through the bootcamp conducted at our college MLR Institute of Technology. Our mentor Ravi Shiva Ram Teja Sir, he taught us with aa hands o n project which boosted our learning process. The bootcamp was learning about Frontend technologies like HTML,CSS,JS and in addition we worked with APIs and learnt about github.</p> </div>
</div>
<div class="elementor-element elementor-element-bc1f768 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bc1f768" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h4 class="elementor-heading-title elementor-size-default">Eshwar Reddy Mandala</h4> </div>
</div>
</div>
</div>
</div>
<div aria-label="3 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" data-slide="3" role="group">
<div class="elementor-element elementor-element-d1fece4 e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="d1fece4" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-830f1f6 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="830f1f6">
<div class="elementor-element elementor-element-c42919e elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c42919e" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-eb6520b elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="eb6520b" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-313bd3d elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="313bd3d" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-7ef7055 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7ef7055" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-7b23cba elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7b23cba" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-a9195ca elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a9195ca" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>A Heartfelt Thank You to My Mentor Siva Ram Teja Sir, I wanted to take a moment to express my deepest gratitude for mentoring magnificently in this 2-day Bootcamp of “WEB MANIA 2.0”. Your mentorship has been a guiding light, shaping not only my professional skills but also my approach to challenges and opportunities.</p> </div>
</div>
<div class="elementor-element elementor-element-c20fee0 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c20fee0" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h4 class="elementor-heading-title elementor-size-default">Mellacheruvu Venkata Naga Nitya Pushkala</h4> </div>
</div>
</div>
</div>
</div>
<div aria-label="4 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" data-slide="4" role="group">
<div class="elementor-element elementor-element-47f35ff e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="47f35ff" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-25a642a e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="25a642a">
<div class="elementor-element elementor-element-e5b845e elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e5b845e" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-862e0d7 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="862e0d7" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-08f76f4 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="08f76f4" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-875ee60 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="875ee60" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-ab1fdba elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ab1fdba" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-4170804 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4170804" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>At present I am learning Java full stack developer course . As far as it was such a great experience and individual mentoring helping a lot and more experienced trainers ,and the most essential thing is practical learning everyday, We all knew that theoretical knowledge itself is not enough . Hands-on experience is also more important to learn and for problem solving . Thank you KishorKumar sir and Codegnan IT Solutions</p> </div>
</div>
<div class="elementor-element elementor-element-631d5d7 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="631d5d7" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h4 class="elementor-heading-title elementor-size-default">Yegireddy Deekshitha</h4> </div>
</div>
</div>
</div>
</div>
<div aria-label="5 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" data-slide="5" role="group">
<div class="elementor-element elementor-element-83ab79f e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="83ab79f" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-2f0cb61 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2f0cb61">
<div class="elementor-element elementor-element-d2bf956 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d2bf956" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-8a59f77 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8a59f77" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-344dad0 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="344dad0" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-4db539c elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4db539c" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-3009b45 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3009b45" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-ece992a elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ece992a" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Hi guys!! I have been learning java FSD in Codegnan. The Trainers are very experienced. I Personally experinced that their teaching method is very good. They are teaching us from scratch . They are providing a good guidance to each and every student. Our trainer Kishor Kumar sir, I never experienced and imagined such a great teaching.</p> </div>
</div>
<div class="elementor-element elementor-element-52e78c9 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="52e78c9" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h4 class="elementor-heading-title elementor-size-default">Boina Sowmya</h4> </div>
</div>
</div>
</div>
</div>
<div aria-label="6 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" data-slide="6" role="group">
<div class="elementor-element elementor-element-53b9a8a e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="53b9a8a" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-336e7c8 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="336e7c8">
<div class="elementor-element elementor-element-511676d elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="511676d" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-9a5440f elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9a5440f" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-6e953a4 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6e953a4" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-a253df9 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a253df9" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-4248fbd elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4248fbd" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-33b6b8e elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="33b6b8e" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>I completed a Python course at Codegnan under the guidance of Manohar Chary sir, and his teaching style is so effective, He is explaining concepts so clearly. I highly recommend Codegnan for their excellent training. Thanks to Manohar Chary sir and the entire Codegnan team!</p> </div>
</div>
<div class="elementor-element elementor-element-02fe432 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="02fe432" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h4 class="elementor-heading-title elementor-size-default">Naresh Bommarathi</h4> </div>
</div>
</div>
</div>
</div>
<div aria-label="7 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" data-slide="7" role="group">
<div class="elementor-element elementor-element-0ac9654 e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="0ac9654" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-adc1caa e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="adc1caa">
<div class="elementor-element elementor-element-9bd01ff elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9bd01ff" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-807d74e elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="807d74e" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-f4069df elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f4069df" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-809f442 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="809f442" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-03e5d70 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="03e5d70" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-dbe5112 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="dbe5112" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>wonderful learning experience at the 2 days web-development bootcamp, conducted by Ram Teja sir, he taught us many fundamentals of web-development while keeping the bootcamp engaging.</p> </div>
</div>
<div class="elementor-element elementor-element-bd98d2b elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bd98d2b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h4 class="elementor-heading-title elementor-size-default">Poojitha</h4> </div>
</div>
</div>
</div>
</div>
<div aria-label="8 of 8" aria-roledescription="slide" class="swiper-slide" data-bglz="1" data-slide="8" role="group">
<div class="elementor-element elementor-element-ae73e3d e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ae73e3d" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-2d76c1f e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2d76c1f">
<div class="elementor-element elementor-element-de1bd2d elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="de1bd2d" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-6d1f360 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6d1f360" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-bc9ad43 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bc9ad43" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-7541664 elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7541664" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-b391e6b elementor-view-default elementor-widget elementor-widget-icon" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b391e6b" data-widget_type="icon.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-wrapper" data-bglz="1">
<div class="elementor-icon" data-bglz="1">
<i aria-hidden="true" class="fas fa-star"></i> </div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-4087e40 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4087e40" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Just finished a 2 days bootcamp on web development by from codegnan, should say it was a great experience and especially under insightful mentorship by Mr. Siva Ram Teja.</p> </div>
</div>
<div class="elementor-element elementor-element-c5fc77b elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c5fc77b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h4 class="elementor-heading-title elementor-size-default">Abhay Emani</h4> </div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="swiper-pagination" data-bglz="1"></div>
</div>
</div>
<div class="elementor-element elementor-element-8b2f0fc elementor-align-center elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8b2f0fc" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-f25d80c e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f25d80c">
<div class="elementor-element elementor-element-cb85326 elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="cb85326" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"> <div class="elementor elementor-29234" data-bglz="1" data-elementor-id="29234" data-elementor-post-type="elementor_library" data-elementor-type="container">
<div class="elementor-element elementor-element-6bc854c0 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="6bc854c0">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-61f68142 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="61f68142" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Courses We Offer</h2> </div>
</div>
<div class="elementor-element elementor-element-54bf8598 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="54bf8598" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Job-Ready Tech Courses for Placements</h2> </div>
</div>
<div class="elementor-element elementor-element-27a54e6e elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="27a54e6e" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Explore mentor-led courses in Python, Java, Full Stack, Data Science, and Machine Learning with Hands-on Real-time Projects, assessments, and interview preparation—everything you need to become job-ready.</p> </div>
</div>
<div class="elementor-element elementor-element-417237ac e-grid e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="417237ac">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-74d56533 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="74d56533" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-1b6c9676 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1b6c9676" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI4MTg2IiwidG9nZ2xlIjpmYWxzZX0%3D">
<img alt="Java Full Stack" class="attachment-large size-large wp-image-27914" decoding="async" height="464" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/03/java-full-stack-1024x594.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/03/java-full-stack-1024x594.pngw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2026/03/java-full-stack-300x174.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/03/java-full-stack-768x445.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/03/java-full-stack-595xh.pngw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2026/03/java-full-stack.pngw3.webp 1028w" width="800"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-20b3a7b2 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="20b3a7b2">
<div class="elementor-element elementor-element-5fe2cb8c elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5fe2cb8c" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI4MTg2IiwidG9nZ2xlIjpmYWxzZX0%3D">Want to become a Java Full Stack Developer?</a></h2> </div>
</div>
<div class="elementor-element elementor-element-b8b6a39 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b8b6a39">
<div class="elementor-element elementor-element-8a5c3ad elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8a5c3ad" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Skills</span> </div>
</div>
<div class="elementor-element elementor-element-2c8ce3d e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2c8ce3d">
<div class="elementor-element elementor-element-8139c3c elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8139c3c" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">OOPS</span> </div>
</div>
<div class="elementor-element elementor-element-32ebf63 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="32ebf63" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Collections</span> </div>
</div>
<div class="elementor-element elementor-element-ce5c72b elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ce5c72b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Multithreading</span> </div>
</div>
<div class="elementor-element elementor-element-e2b46b6 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e2b46b6" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Spring Boot </span> </div>
</div>
<div class="elementor-element elementor-element-d62969f elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d62969f" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">REST APIs</span> </div>
</div>
<div class="elementor-element elementor-element-95dc878 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="95dc878" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">HTML</span> </div>
</div>
<div class="elementor-element elementor-element-b6f4edb elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b6f4edb" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">CSS</span> </div>
</div>
<div class="elementor-element elementor-element-0dd9739 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="0dd9739" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">React</span> </div>
</div>
<div class="elementor-element elementor-element-86c43b5 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="86c43b5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">MySQL / PostgreSQL
</span> </div>
</div>
<div class="elementor-element elementor-element-b877a20 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b877a20" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">AWS basics</span> </div>
</div>
<div class="elementor-element elementor-element-a1194e6 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a1194e6" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Docker</span> </div>
</div>
<div class="elementor-element elementor-element-c2fc1d0 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c2fc1d0" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Microservices</span> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-7c0612c e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="7c0612c">
<div class="elementor-element elementor-element-e6995b2 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e6995b2" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">This Course Structured as</span> </div>
</div>
<div class="elementor-element elementor-element-d87d02a elementor-icon-list--layout-inline elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d87d02a" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/567ae74c8adc221fc0111e002d687d89.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">6 Hours / Day​</span>
</li>
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e704518431092a88d6904a1d94b6ec18.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">16 Exams</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-9c39662 elementor-icon-list--layout-inline elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9c39662" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/9adef72aa1fd3b00c04d4ff1a38279b0.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text"> Real Projects</span>
</li>
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/47bbadc0118d297d58ab329788443b5e.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">Placement Bootcamp</span>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-f0872fc e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f0872fc">
<div class="elementor-element elementor-element-4bdcafd elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4bdcafd" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Career Path</span> </div>
</div>
<div class="elementor-element elementor-element-4514b2d e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4514b2d">
<div class="elementor-element elementor-element-c34fd2c elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c34fd2c" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Trainee Java Developer</span> </div>
</div>
<div class="elementor-element elementor-element-102ae52 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="102ae52" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Junior Backend Developer</span> </div>
</div>
<div class="elementor-element elementor-element-e71f857 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e71f857" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Full Stack Developer</span> </div>
</div>
<div class="elementor-element elementor-element-53b6d5b elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="53b6d5b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Senior Backend Engineer
</span> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-34f51d4d e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="34f51d4d">
<div class="elementor-element elementor-element-5b537575 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="5b537575">
<div class="elementor-element elementor-element-380d236e elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="380d236e" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Average Salary</h2> </div>
</div>
<div class="elementor-element elementor-element-12e751ba elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="12e751ba" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">₹5 - 10 LPA</h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-1ac80ba4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="1ac80ba4">
<div class="elementor-element elementor-element-10a62dd4 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="10a62dd4" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Top Companies hiring</h2> </div>
</div>
<div class="elementor-element elementor-element-2c2f862b e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2c2f862b">
<div class="elementor-element elementor-element-15e7ac3e e-grid-align-left elementor-shape-rounded elementor-grid-0 elementor-widget elementor-widget-social-icons" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="15e7ac3e" data-widget_type="social-icons.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-social-icons-wrapper elementor-grid" data-bglz="1" role="list">
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Google logo elementor-repeater-item-9c1307a" target="_blank">
<span class="elementor-screen-only">Google Logo</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0ff3850893564fa053d51b6c3ef8e5c1.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Amazon elementor-repeater-item-f134a12" target="_blank">
<span class="elementor-screen-only">Amazon</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/15fac6b9d9580e3237577e61f2f6a5b9.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Meta logo elementor-repeater-item-12db38f" target="_blank">
<span class="elementor-screen-only">Meta Logo</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/bbaa6dc6f2fb393f750fa1676efedd19.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Microsoft logo elementor-repeater-item-6c89834" target="_blank">
<span class="elementor-screen-only">Microsoft Logo</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/b15a4e4595d17b5fe0e8b934c48480e0.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-1542f6a2 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1542f6a2" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-443d381 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="443d381" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-1e6bb0a elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1e6bb0a" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI4MTgzIiwidG9nZ2xlIjpmYWxzZX0%3D">
<img alt="Python Full Stack Course by Codegnan" class="attachment-large size-large wp-image-27925" decoding="async" height="464" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/03/python-full-stack-1024x594.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/03/python-full-stack-1024x594.pngw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2026/03/python-full-stack-300x174.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/03/python-full-stack-768x445.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/03/python-full-stack-595xh.pngw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2026/03/python-full-stack.pngw3.webp 1028w" width="800"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-89fc533 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="89fc533">
<div class="elementor-element elementor-element-3559c75 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3559c75" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI4MTgzIiwidG9nZ2xlIjpmYWxzZX0%3D">Want to become a Python Full Stack Developer?</a></h2> </div>
</div>
<div class="elementor-element elementor-element-59a2b3a e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="59a2b3a">
<div class="elementor-element elementor-element-9ac302e elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9ac302e" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Skills</span> </div>
</div>
<div class="elementor-element elementor-element-103f11e e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="103f11e">
<div class="elementor-element elementor-element-2e7fdb7 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2e7fdb7" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Python</span> </div>
</div>
<div class="elementor-element elementor-element-ed22375 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ed22375" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Flask</span> </div>
</div>
<div class="elementor-element elementor-element-a30a36c elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a30a36c" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">React </span> </div>
</div>
<div class="elementor-element elementor-element-9c18387 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9c18387" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">HTML</span> </div>
</div>
<div class="elementor-element elementor-element-070f542 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="070f542" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">CSS</span> </div>
</div>
<div class="elementor-element elementor-element-7c15214 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7c15214" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">React</span> </div>
</div>
<div class="elementor-element elementor-element-37d8e70 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="37d8e70" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">MongoDB </span> </div>
</div>
<div class="elementor-element elementor-element-c04866d elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c04866d" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">PostgreSQL</span> </div>
</div>
<div class="elementor-element elementor-element-2a052b5 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2a052b5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">PostgreSQL</span> </div>
</div>
<div class="elementor-element elementor-element-fc4a1be elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="fc4a1be" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">REST APIs</span> </div>
</div>
<div class="elementor-element elementor-element-ba1b5e5 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ba1b5e5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Authentication (JWT)</span> </div>
</div>
<div class="elementor-element elementor-element-9c516e5 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9c516e5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">AWS basics</span> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-18ac2a1 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="18ac2a1">
<div class="elementor-element elementor-element-04fb356 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="04fb356" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">This Course Structured as</span> </div>
</div>
<div class="elementor-element elementor-element-875c96f elementor-icon-list--layout-inline elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="875c96f" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/567ae74c8adc221fc0111e002d687d89.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">6 Hours / Day​</span>
</li>
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e704518431092a88d6904a1d94b6ec18.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">16 Exams</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-eb627b4 elementor-icon-list--layout-inline elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="eb627b4" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/9adef72aa1fd3b00c04d4ff1a38279b0.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text"> Real Projects</span>
</li>
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/47bbadc0118d297d58ab329788443b5e.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">Placement Bootcamp</span>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-ccb9cb1 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ccb9cb1">
<div class="elementor-element elementor-element-af12df7 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="af12df7" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Career Path</span> </div>
</div>
<div class="elementor-element elementor-element-8171bcc e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="8171bcc">
<div class="elementor-element elementor-element-d82a27e elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d82a27e" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Python Developer
</span> </div>
</div>
<div class="elementor-element elementor-element-40d769c elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="40d769c" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Backend Developer</span> </div>
</div>
<div class="elementor-element elementor-element-497c6eb elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="497c6eb" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Full Stack Developer</span> </div>
</div>
<div class="elementor-element elementor-element-7d510ac elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7d510ac" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Startup Engineer / Freelancer</span> </div>
</div>
<div class="elementor-element elementor-element-8e35c50 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8e35c50" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">SaaS Product Developer</span> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-917c187 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="917c187">
<div class="elementor-element elementor-element-1155af1 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="1155af1">
<div class="elementor-element elementor-element-3b28407 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3b28407" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Average Salary</h2> </div>
</div>
<div class="elementor-element elementor-element-75ceba5 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="75ceba5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">₹4 - 10 LPA</h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-16a9ae3 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="16a9ae3">
<div class="elementor-element elementor-element-170816e elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="170816e" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Top Companies hiring</h2> </div>
</div>
<div class="elementor-element elementor-element-402aa57 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="402aa57">
<div class="elementor-element elementor-element-4de725a e-grid-align-left elementor-shape-rounded elementor-grid-0 elementor-widget elementor-widget-social-icons" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4de725a" data-widget_type="social-icons.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-social-icons-wrapper elementor-grid" data-bglz="1" role="list">
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Amazon elementor-repeater-item-9c1307a" target="_blank">
<span class="elementor-screen-only">Amazon</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/15fac6b9d9580e3237577e61f2f6a5b9.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Cloud icon elementor-repeater-item-f134a12" target="_blank">
<span class="elementor-screen-only">Cloud Icon</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/43086c44281ec3bcc95433bd93f9c249.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Meta logo elementor-repeater-item-12db38f" target="_blank">
<span class="elementor-screen-only">Meta Logo</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/bbaa6dc6f2fb393f750fa1676efedd19.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-TCS elementor-repeater-item-6c89834" target="_blank">
<span class="elementor-screen-only">TCS</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/1688e286098935bc0c75308d1d4e62ee.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-6cb54eb elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6cb54eb" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-00d09fd e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="00d09fd" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-aeafd24 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="aeafd24" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjMwNDkxIiwidG9nZ2xlIjpmYWxzZX0%3D">
<img alt="Data Analytics Course" class="attachment-large size-large wp-image-30514" decoding="async" height="298" loading="lazy" sizes="(max-width: 514px) 100vw, 514px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/04/data-analytics-online.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/04/data-analytics-online.pngw3.webp 514w, https://codegnan.com/wp-content/w3-webp/uploads/2026/04/data-analytics-online-300x174.pngw3.webp 300w" width="514"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-f9c3fe7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f9c3fe7">
<div class="elementor-element elementor-element-e7f265b elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e7f265b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjMwNDkxIiwidG9nZ2xlIjpmYWxzZX0%3D">Want to become a Data Analyst?</a></h2> </div>
</div>
<div class="elementor-element elementor-element-a4e8f8b e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="a4e8f8b">
<div class="elementor-element elementor-element-2786650 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2786650" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Skills</span> </div>
</div>
<div class="elementor-element elementor-element-d4b9235 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="d4b9235">
<div class="elementor-element elementor-element-95f54f3 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="95f54f3" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Python</span> </div>
</div>
<div class="elementor-element elementor-element-9fe5084 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9fe5084" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">NumPy</span> </div>
</div>
<div class="elementor-element elementor-element-6cf514b elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6cf514b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Pandas</span> </div>
</div>
<div class="elementor-element elementor-element-77aeb6b elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="77aeb6b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">EDA</span> </div>
</div>
<div class="elementor-element elementor-element-497d50b elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="497d50b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Matplotlib</span> </div>
</div>
<div class="elementor-element elementor-element-43031f1 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="43031f1" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Seaborn</span> </div>
</div>
<div class="elementor-element elementor-element-fe0e8f2 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="fe0e8f2" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Power BI </span> </div>
</div>
<div class="elementor-element elementor-element-211aac9 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="211aac9" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Deep Learning</span> </div>
</div>
<div class="elementor-element elementor-element-46b9be5 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="46b9be5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">SQL </span> </div>
</div>
<div class="elementor-element elementor-element-802c424 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="802c424" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">TensorFlow </span> </div>
</div>
<div class="elementor-element elementor-element-7eeab24 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7eeab24" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">PyTorch</span> </div>
</div>
<div class="elementor-element elementor-element-8cb0239 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8cb0239" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Data Visualization</span> </div>
</div>
<div class="elementor-element elementor-element-09a6893 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="09a6893" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Statistical Analysis</span> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-b6311cc e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b6311cc">
<div class="elementor-element elementor-element-d6121d4 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d6121d4" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">This Course Structured as</span> </div>
</div>
<div class="elementor-element elementor-element-c1d5b1c elementor-icon-list--layout-inline elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c1d5b1c" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/567ae74c8adc221fc0111e002d687d89.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">6 Hours / Day​</span>
</li>
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e704518431092a88d6904a1d94b6ec18.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">16 Exams</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-9f2c97a elementor-icon-list--layout-inline elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9f2c97a" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/9adef72aa1fd3b00c04d4ff1a38279b0.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text"> Real Projects</span>
</li>
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/47bbadc0118d297d58ab329788443b5e.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">Placement Bootcamp</span>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-bfb897c e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bfb897c">
<div class="elementor-element elementor-element-a1ff530 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a1ff530" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Career Path</span> </div>
</div>
<div class="elementor-element elementor-element-4556b2c e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4556b2c">
<div class="elementor-element elementor-element-b07fedd elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b07fedd" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Data Analyst</span> </div>
</div>
<div class="elementor-element elementor-element-852c8c0 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="852c8c0" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Business Analyst</span> </div>
</div>
<div class="elementor-element elementor-element-1935d5c elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1935d5c" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Senior Data Analyst</span> </div>
</div>
<div class="elementor-element elementor-element-2de8c51 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2de8c51" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Analytics Manager</span> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-24d30c5 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="24d30c5">
<div class="elementor-element elementor-element-d4b4e13 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="d4b4e13">
<div class="elementor-element elementor-element-3e24b2f elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3e24b2f" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Average Salary</h2> </div>
</div>
<div class="elementor-element elementor-element-1b35255 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1b35255" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">₹6 - 20 LPA</h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-202bff7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="202bff7">
<div class="elementor-element elementor-element-6d9dcba elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6d9dcba" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Top Companies hiring</h2> </div>
</div>
<div class="elementor-element elementor-element-c3a0aed e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="c3a0aed">
<div class="elementor-element elementor-element-2badad3 e-grid-align-left elementor-shape-rounded elementor-grid-0 elementor-widget elementor-widget-social-icons" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2badad3" data-widget_type="social-icons.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-social-icons-wrapper elementor-grid" data-bglz="1" role="list">
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-wipro elementor-repeater-item-9c1307a" target="_blank">
<span class="elementor-screen-only">Wipro</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7213a2be7e4a0e9a4131bc31248647d.svg" height="31" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='31'%20height='31'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="31"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Infosys elementor-repeater-item-f134a12" target="_blank">
<span class="elementor-screen-only">Infosys</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/bc8e357e33cb43b427f942d2654b41b5.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-zoho elementor-repeater-item-12db38f" target="_blank">
<span class="elementor-screen-only">Zoho</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/a1a23a94fdb809758f19d0610efdb93f.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Microsoft logo elementor-repeater-item-6c89834" target="_blank">
<span class="elementor-screen-only">Microsoft Logo</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/b15a4e4595d17b5fe0e8b934c48480e0.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-8a62f33 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8a62f33" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-d0de384 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="d0de384" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-a9d51dc elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a9d51dc" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjQyMTYyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<img alt="DS with AI" class="attachment-large size-large wp-image-52735" decoding="async" height="463" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/04/DS-with-AI.jpgw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/04/DS-with-AI.jpgw3.webp 800w, https://codegnan.com/wp-content/w3-webp/uploads/2026/04/DS-with-AI-300x174.jpgw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/04/DS-with-AI-768x444.jpgw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/04/DS-with-AI-595xh.jpgw3.webp 595w" width="800"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-3996f4b e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3996f4b">
<div class="elementor-element elementor-element-b003606 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b003606" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjQyMTYyIiwidG9nZ2xlIjpmYWxzZX0%3D">Want to become a Data Scientist with AI?</a></h2> </div>
</div>
<div class="elementor-element elementor-element-d732e96 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="d732e96">
<div class="elementor-element elementor-element-964b1f5 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="964b1f5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Skills</span> </div>
</div>
<div class="elementor-element elementor-element-2c0f307 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2c0f307">
<div class="elementor-element elementor-element-d0a6d2d elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d0a6d2d" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Python</span> </div>
</div>
<div class="elementor-element elementor-element-eb40587 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="eb40587" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">NumPy</span> </div>
</div>
<div class="elementor-element elementor-element-a655615 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a655615" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Pandas</span> </div>
</div>
<div class="elementor-element elementor-element-a7b46ea elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a7b46ea" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Excel</span> </div>
</div>
<div class="elementor-element elementor-element-bba80d6 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bba80d6" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Power BI </span> </div>
</div>
<div class="elementor-element elementor-element-7346e3e elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7346e3e" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">DAX</span> </div>
</div>
<div class="elementor-element elementor-element-696e152 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="696e152" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">SQL </span> </div>
</div>
<div class="elementor-element elementor-element-f3576d3 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f3576d3" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Data Visualization
</span> </div>
</div>
<div class="elementor-element elementor-element-f010839 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f010839" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Statistics</span> </div>
</div>
<div class="elementor-element elementor-element-6032b55 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6032b55" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Generative AI
</span> </div>
</div>
<div class="elementor-element elementor-element-22833ea elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="22833ea" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">AI-Assisted Analytics</span> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-52d9fd2 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="52d9fd2">
<div class="elementor-element elementor-element-871d16a elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="871d16a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">This Course Structured as</span> </div>
</div>
<div class="elementor-element elementor-element-ac59e48 elementor-icon-list--layout-inline elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ac59e48" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/567ae74c8adc221fc0111e002d687d89.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">6 Hours / Day​</span>
</li>
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e704518431092a88d6904a1d94b6ec18.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">16 Exams</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-5782d82 elementor-icon-list--layout-inline elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5782d82" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/9adef72aa1fd3b00c04d4ff1a38279b0.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text"> Real Projects</span>
</li>
<li class="elementor-icon-list-item elementor-inline-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/47bbadc0118d297d58ab329788443b5e.svg" height="12" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='12'%20height='12'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="12"/> </span>
<span class="elementor-icon-list-text">Placement Bootcamp</span>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-752f387 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="752f387">
<div class="elementor-element elementor-element-f31947d elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f31947d" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Career Path</span> </div>
</div>
<div class="elementor-element elementor-element-3cd55c3 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3cd55c3">
<div class="elementor-element elementor-element-60723fa elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="60723fa" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Data Analyst</span> </div>
</div>
<div class="elementor-element elementor-element-43a5405 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="43a5405" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Business Analyst</span> </div>
</div>
<div class="elementor-element elementor-element-08c7b90 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="08c7b90" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">BI Analyst
</span> </div>
</div>
<div class="elementor-element elementor-element-a9ca371 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a9ca371" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Senior Data Analyst</span> </div>
</div>
<div class="elementor-element elementor-element-b913b6a elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b913b6a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<span class="elementor-heading-title elementor-size-default">Analytics Manager</span> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-2291b37 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2291b37">
<div class="elementor-element elementor-element-201a843 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="201a843">
<div class="elementor-element elementor-element-3e6a60d elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3e6a60d" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Average Salary</h2> </div>
</div>
<div class="elementor-element elementor-element-80d9b7a elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="80d9b7a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">₹6 - 20 LPA</h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-cecfa59 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="cecfa59">
<div class="elementor-element elementor-element-d7df5ef elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d7df5ef" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Top Companies hiring</h2> </div>
</div>
<div class="elementor-element elementor-element-77ad19d e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="77ad19d">
<div class="elementor-element elementor-element-2537448 e-grid-align-left elementor-shape-rounded elementor-grid-0 elementor-widget elementor-widget-social-icons" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2537448" data-widget_type="social-icons.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-social-icons-wrapper elementor-grid" data-bglz="1" role="list">
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-wipro elementor-repeater-item-9c1307a" target="_blank">
<span class="elementor-screen-only">Wipro</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7213a2be7e4a0e9a4131bc31248647d.svg" height="31" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='31'%20height='31'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="31"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Infosys elementor-repeater-item-f134a12" target="_blank">
<span class="elementor-screen-only">Infosys</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/bc8e357e33cb43b427f942d2654b41b5.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-zoho elementor-repeater-item-12db38f" target="_blank">
<span class="elementor-screen-only">Zoho</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/a1a23a94fdb809758f19d0610efdb93f.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-Microsoft logo elementor-repeater-item-6c89834" target="_blank">
<span class="elementor-screen-only">Microsoft Logo</span>
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/b15a4e4595d17b5fe0e8b934c48480e0.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </a>
</span>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-778aec0 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="778aec0" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-04efaf1 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="04efaf1" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-78fef12 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="78fef12" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Awards</h2> </div>
</div>
<div class="elementor-element elementor-element-15f1496 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="15f1496" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Our Awards &amp; Recognition</h2> </div>
</div>
<div class="elementor-element elementor-element-b114311 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b114311">
<div class="elementor-element elementor-element-f845507 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f845507">
<div class="elementor-element elementor-element-5f3be7d elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5f3be7d" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan Award" class="attachment-medium size-medium wp-image-23528" decoding="async" height="300" loading="lazy" sizes="(max-width: 173px) 100vw, 173px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/award-173x300.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/award-173x300.pngw3.webp 173w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/award.pngw3.webp 491w" width="173"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-7de7b85 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="7de7b85">
<div class="elementor-element elementor-element-ad682ac elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ad682ac" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<p class="elementor-heading-title elementor-size-default">Recognised as</p> </div>
</div>
<div class="elementor-element elementor-element-050fb5b elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="050fb5b" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Business Success 
<br/>Award</h2> </div>
</div>
<div class="elementor-element elementor-element-0083d6a elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="0083d6a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">By Quantum Leap in 2025</h2> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-6b58580 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6b58580" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>At Codegnan, every milestone is a reflection of our commitment to excellence and impact. Among 200 businesses, we were honored with this prestigious award in front of an audience of 1,900 business owners a recognition that strengthens our brand value and deepens our responsibility.</p> </div>
</div>
<div class="elementor-element elementor-element-229f56e elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="229f56e" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan achievement" class="attachment-full size-full wp-image-23529" decoding="async" height="488" loading="lazy" sizes="(max-width: 1208px) 100vw, 1208px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Background.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Background.pngw3.webp 1208w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Background-300x121.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Background-1024x414.pngw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Background-768x310.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Background-595xh.pngw3.webp 595w" width="1208"/> </div>
</div>
<div class="elementor-element elementor-element-60efc18 elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="60efc18" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"> <style>
            .award-title{
                color: #fff;
            }
            .award-title h2{
                font-family: "Best Quotes", sans-serif !important;
                text-align:center;
                font-size:60px;
            }
            @font-face {
                font-family: "Best Quotes";
                src: url('https://codegnan.com/wp-content/themes/hello-theme-child-master/fonts/BestQuotes.ttf') format("truetype");
                font-weight: normal;
                font-style: normal;
            }
            .award-title .single-text.active{
                color: #F86F32;
                transition: .3s;
            }
            @media(max-width:768px){
                .award-title h2
                {
                    font-size: 28px;
                }
            }
        </style>
<div class="award-title" data-bglz="1">
<h2>
<span class="single-text active">Codegnan</span>
                ==
                <span class="single-text">Brand</span>
                ==
                <span class="single-text">Promise</span>
                ==
                <span class="single-text">Placements</span>
</h2>
</div>
<script type="lazyJs">
            document.addEventListener("DOMContentLoaded", function(){
                let items = document.querySelectorAll('.award-title .single-text');
                let index = 0;

                setInterval(() => {
                    items[index].classList.remove('active');
                    index = (index + 1) % items.length; // move to next, loop back
                    items[index].classList.add('active');
                }, 800); // 800ms speed — adjust as needed
            });
        </script>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-ce42e50 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ce42e50" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-c66150f e-flex e-con-boxed e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="c66150f" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-3fa69a4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3fa69a4">
<div class="elementor-element elementor-element-40b6364 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="40b6364">
<div class="elementor-element elementor-element-997ccef elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="997ccef" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Features</h2> </div>
</div>
<div class="elementor-element elementor-element-cb8e2cd elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="cb8e2cd" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Why Codegnan</h2> </div>
</div>
<div class="elementor-element elementor-element-777963d elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="777963d" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>At Codegnan, we bridge the gap between academic learning and industry expectations.</p> </div>
</div>
</div>
<div class="elementor-element elementor-element-a59753d e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="a59753d">
<div class="elementor-element elementor-element-667a6ad elementor-widget elementor-widget-image-carousel" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="667a6ad" data-settings='{"slides_to_show":"3","navigation":"none","image_spacing_custom":{"unit":"px","size":8,"sizes":[]},"slides_to_show_mobile":"3","slides_to_show_tablet":"6","image_spacing_custom_mobile":{"unit":"px","size":6,"sizes":[]},"image_spacing_custom_tablet":{"unit":"px","size":12,"sizes":[]},"autoplay":"yes","pause_on_hover":"yes","pause_on_interaction":"yes","autoplay_speed":5000,"infinite":"yes","speed":500}' data-widget_type="image-carousel.default">
<div class="elementor-widget-container" data-bglz="1">
<div aria-label="Image Carousel" aria-roledescription="carousel" class="elementor-image-carousel-wrapper swiper" data-bglz="1" dir="ltr" role="region">
<div aria-live="off" class="elementor-image-carousel swiper-wrapper" data-bglz="1">
<div aria-label="1 of 5" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="TEKSAN-logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-25.png" width="100"/></figure></div><div aria-label="2 of 5" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="VOYA-logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-26.png" width="100"/></figure></div><div aria-label="3 of 5" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="temenos-logo" class="swiper-slide-image" decoding="async" height="30" loading="lazy" src="https://codegnan.com/wp-content/uploads/2025/11/Company-24.png" width="100"/></figure></div><div aria-label="4 of 5" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="IIT Bombay" class="swiper-slide-image" decoding="async" height="29" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/04/image-10-1.png" width="100"/></figure></div><div aria-label="5 of 5" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="Stanford University" class="swiper-slide-image" decoding="async" height="34" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/04/image-11.png" width="100"/></figure></div> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-c99569c elementor-mobile-align-center elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c99569c" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-phone-alt"></i> </span>
<span class="elementor-button-text">Request Call</span>
</span>
</a>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-b90c0c2 e-transform elementor-hidden-mobile elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b90c0c2" data-settings='{"_transform_scale_effect":{"unit":"px","size":1.2,"sizes":[]},"_transform_scale_effect_tablet":{"unit":"px","size":"","sizes":[]},"_transform_scale_effect_mobile":{"unit":"px","size":"","sizes":[]}}' data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Lines" class="attachment-large size-large wp-image-24550" decoding="async" height="361" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Lines-BG-1.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Lines-BG-1.pngw3.webp 952w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Lines-BG-1-300x136.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Lines-BG-1-768x347.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Lines-BG-1-595xh.pngw3.webp 595w" width="800"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-8408ed3 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="8408ed3">
<div class="elementor-element elementor-element-84e5c96 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="84e5c96">
<div class="elementor-element elementor-element-874ae37 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="874ae37" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-0e228cf e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="0e228cf">
<div class="elementor-element elementor-element-e98a88e elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e98a88e" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Hands-On Learning" class="attachment-large size-large wp-image-24410" decoding="async" height="523" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wfvyubhqeyuivwge-scaled-1024x669.jpgw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wfvyubhqeyuivwge-scaled-1024x669.jpgw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wfvyubhqeyuivwge-scaled-300x196.jpgw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wfvyubhqeyuivwge-scaled-768x502.jpgw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wfvyubhqeyuivwge-scaled-1536x1003.jpgw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wfvyubhqeyuivwge-scaled-595xh.jpgw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wfvyubhqeyuivwge-scaled.jpgw3.webp 1920w" width="800"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-baa0747 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="baa0747">
<div class="elementor-element elementor-element-a2fdb31 elementor-view-default elementor-position-block-start elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a2fdb31" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/57140f0f9de7e45f60797ff1243b9a42.svg" height="43" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='43'%20height='43'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="43"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Hands-On Learning						</span>
</h3>
<p class="elementor-icon-box-description">
						Learn by doing every concept is backed by real-world projects and coding practice that make you industry-ready.					</p>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-ef44cef e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ef44cef" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-7991c6a e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="7991c6a">
<div class="elementor-element elementor-element-dbf9a01 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="dbf9a01" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Communication Skills" class="attachment-large size-large wp-image-24409" decoding="async" height="481" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/utfytyftrs54esx-scaled-1024x616.jpgw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/utfytyftrs54esx-scaled-1024x616.jpgw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/utfytyftrs54esx-scaled-300x180.jpgw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/utfytyftrs54esx-scaled-768x462.jpgw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/utfytyftrs54esx-scaled-1536x924.jpgw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/utfytyftrs54esx-scaled-595xh.jpgw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/utfytyftrs54esx-scaled.jpgw3.webp 1920w" width="800"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-1be13ea e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="1be13ea">
<div class="elementor-element elementor-element-e673939 elementor-view-default elementor-position-block-start elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e673939" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/6a81e1e9d04cb3a7e1df96876fc29007.svg" height="43" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='43'%20height='43'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="43"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Communication skills						</span>
</h3>
<p class="elementor-icon-box-description">
						Boost your confidence through daily speaking activities, group discussions, and presentation sessions that prepare you for interviews and teamwork.					</p>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-91bcba8 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="91bcba8">
<div class="elementor-element elementor-element-bad42b5 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bad42b5">
<div class="elementor-element elementor-element-41db0ed e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="41db0ed">
<div class="elementor-element elementor-element-d9cc004 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d9cc004" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Mock Interview ai-assisted" class="attachment-medium_large size-medium_large wp-image-24407" decoding="async" height="454" loading="lazy" sizes="(max-width: 768px) 100vw, 768px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/g34uvrbhuir3ih-scaled-768x454.jpgw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/g34uvrbhuir3ih-scaled-768x454.jpgw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/g34uvrbhuir3ih-scaled-300x177.jpgw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/g34uvrbhuir3ih-scaled-1024x605.jpgw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/g34uvrbhuir3ih-scaled-1536x908.jpgw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/g34uvrbhuir3ih-scaled-595xh.jpgw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/g34uvrbhuir3ih-scaled.jpgw3.webp 1920w" width="768"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-0e763b2 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="0e763b2">
<div class="elementor-element elementor-element-2eaa5bf elementor-view-default elementor-position-block-start elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2eaa5bf" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/64371f494371ce4c8474667586a79e02.svg" height="43" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='43'%20height='43'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="43"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Mock interviews 						</span>
</h3>
<p class="elementor-icon-box-description">
						Face real interview simulations with expert mentors to identify your strengths, fix weaknesses, and gain confidence before the actual placement.					</p>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-42135f0 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="42135f0">
<div class="elementor-element elementor-element-12c5c31 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="12c5c31">
<div class="elementor-element elementor-element-f7df794 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f7df794" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Placement training" class="attachment-large size-large wp-image-24406" decoding="async" height="427" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/dwbviugq3ur8yeh-scaled-1024x546.jpgw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/dwbviugq3ur8yeh-scaled-1024x546.jpgw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/dwbviugq3ur8yeh-scaled-300x160.jpgw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/dwbviugq3ur8yeh-scaled-768x410.jpgw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/dwbviugq3ur8yeh-scaled-1536x819.jpgw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/dwbviugq3ur8yeh-scaled-595xh.jpgw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/dwbviugq3ur8yeh-scaled.jpgw3.webp 1920w" width="800"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-b47d34a e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b47d34a">
<div class="elementor-element elementor-element-a0fbbfc elementor-view-default elementor-position-block-start elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a0fbbfc" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/9268042f04863468e405b7b20e9af39b.svg" height="43" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='43'%20height='43'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="43"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Placement focused Training 						</span>
</h3>
<p class="elementor-icon-box-description">
						Every class, task, and test is designed with one goal to help you land your dream IT job.					</p>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-1b06501 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="1b06501">
<div class="elementor-element elementor-element-5ababd7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="5ababd7">
<div class="elementor-element elementor-element-a91859d elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a91859d" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="1-to-1 mentoring" class="attachment-large size-large wp-image-24408" decoding="async" height="425" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/ioehgvuihui23ewvsbd-scaled-1024x544.jpgw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/ioehgvuihui23ewvsbd-scaled-1024x544.jpgw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/ioehgvuihui23ewvsbd-scaled-300x159.jpgw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/ioehgvuihui23ewvsbd-scaled-768x408.jpgw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/ioehgvuihui23ewvsbd-scaled-1536x816.jpgw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/ioehgvuihui23ewvsbd-scaled-595xh.jpgw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/ioehgvuihui23ewvsbd-scaled.jpgw3.webp 1920w" width="800"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-23054da e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="23054da">
<div class="elementor-element elementor-element-617021d elementor-view-default elementor-position-block-start elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="617021d" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/ea12e3b60e134caa79e659210d44bd70.svg" height="43" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='43'%20height='43'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="43"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							One to one mentoring						</span>
</h3>
<p class="elementor-icon-box-description">
						Get personal guidance from mentors who track your progress, clear your doubts, and shape your learning path.					</p>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-f82c0a1 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f82c0a1">
<div class="elementor-element elementor-element-5afbaf7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="5afbaf7" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-2c625f1 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2c625f1">
<div class="elementor-element elementor-element-bf1e99d elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bf1e99d" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Students practice session by Codegnan" class="attachment-large size-large wp-image-24411" decoding="async" height="445" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wrvgiq3wbjiorj3b9wy8euefd-scaled-1024x570.jpgw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wrvgiq3wbjiorj3b9wy8euefd-scaled-1024x570.jpgw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wrvgiq3wbjiorj3b9wy8euefd-scaled-300x167.jpgw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wrvgiq3wbjiorj3b9wy8euefd-scaled-768x427.jpgw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wrvgiq3wbjiorj3b9wy8euefd-scaled-1536x854.jpgw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wrvgiq3wbjiorj3b9wy8euefd-scaled-595xh.jpgw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/wrvgiq3wbjiorj3b9wy8euefd-scaled.jpgw3.webp 1920w" width="800"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-adbb507 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="adbb507">
<div class="elementor-element elementor-element-e811c3f elementor-view-default elementor-position-block-start elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e811c3f" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/6a81e1e9d04cb3a7e1df96876fc29007.svg" height="43" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='43'%20height='43'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="43"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Practice sessions 						</span>
</h3>
<p class="elementor-icon-box-description">
						Daily coding challenges and revision sessions ensure your skills stay sharp and your concepts stay strong.					</p>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-3c13ccf e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3c13ccf" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-e1e52a6 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e1e52a6">
<div class="elementor-element elementor-element-70ea8b0 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="70ea8b0" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Customized LMS dashboard" class="attachment-large size-large wp-image-24412" decoding="async" height="558" loading="lazy" sizes="(max-width: 800px) 100vw, 800px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/yhgvcdsg67cft-scaled-1024x714.jpgw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/yhgvcdsg67cft-scaled-1024x714.jpgw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/yhgvcdsg67cft-scaled-300x209.jpgw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/yhgvcdsg67cft-scaled-768x535.jpgw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/yhgvcdsg67cft-scaled-1536x1070.jpgw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/yhgvcdsg67cft-scaled-595xh.jpgw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/yhgvcdsg67cft-scaled.jpgw3.webp 1920w" width="800"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-17796d5 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="17796d5">
<div class="elementor-element elementor-element-14f12ab elementor-view-default elementor-position-block-start elementor-mobile-position-block-start elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="14f12ab" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/57140f0f9de7e45f60797ff1243b9a42.svg" height="43" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='43'%20height='43'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="43"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Customised LMS						</span>
</h3>
<p class="elementor-icon-box-description">
						Access a personalized learning platform built just for you — track progress, revisit lessons, and learn at your own pace.					</p>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-b27ab64 e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b27ab64">
<div class="elementor-element elementor-element-5224ddb elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5224ddb" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"> <div class="elementor elementor-28214" data-bglz="1" data-elementor-id="28214" data-elementor-post-type="elementor_library" data-elementor-type="container">
<div class="elementor-element elementor-element-5f878f49 e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="5f878f49">
<div class="elementor-element elementor-element-2cc7c8e elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2cc7c8e" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1">
<section class="cg-placed-students-section" data-bglz="1" id="cg-placed-students">
<div class="cg-placed-students-container" data-bglz="1">
<!-- Section Header -->
<div class="cg-placed-header" data-bglz="1">
<span class="cg-placed-eyebrow">
                    Student Success Stories
                </span>
<h2>
                    Our Students Are Getting Placed
                </h2>
<p>
                    See where our students are starting their careers after completing
                    their training with Codegnan.
                </p>
</div>
<!-- Students -->
<div aria-live="polite" class="cg-students-grid" data-api="https://lms-main-backend-prod.codegnan.com/api/v1/public/placed-students" data-bglz="1" data-limit="9" data-page="1"></div>
<!-- Loading -->
<div class="cg-students-loading" data-bglz="1">
<div class="cg-spinner" data-bglz="1"></div>
<span>Loading placed students...</span>
</div>
<!-- Error -->
<div class="cg-students-error" data-bglz="1" style="display:none;">
                Unable to load placement information. Please try again later.
            </div>
<!-- Load More -->
<div class="cg-students-load-more-wrap" data-bglz="1" style="display:none;">
<button class="cg-students-load-more" type="button">
                    Load More Students
                </button>
</div>
</div>
</section>
<style>
/* =========================================================
   CODEGNAN PLACED STUDENTS
   Blue Theme
   ========================================================= */

.cg-placed-students-section {
    width: 100%;
    padding: 85px 20px;
    background: #f5f9ff;
    box-sizing: border-box;
}

.cg-placed-students-container {
    max-width: 1200px;
    margin: 0 auto;
}

/* ---------------------------------------------------------
   HEADER
--------------------------------------------------------- */

.cg-placed-header {
    max-width: 760px;
    margin: 0 auto 50px;
    text-align: center;
}

.cg-placed-eyebrow {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 14px;
    padding: 7px 16px;
    border-radius: 50px;
    background: #eaf3ff;
    color: #1769e0;
    font-size: 13px;
    line-height: 1;
    font-weight: 700;
}

.cg-placed-header h2 {
    margin: 0 0 16px;
    color: #102a43;
    font-size: 42px;
    line-height: 1.15;
    font-weight: 800;
    letter-spacing: -0.6px;
}

.cg-placed-header p {
    max-width: 680px;
    margin: 0 auto;
    color: #62748a;
    font-size: 17px;
    line-height: 1.7;
}

/* ---------------------------------------------------------
   STUDENTS GRID
--------------------------------------------------------- */

.cg-students-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
}

/* ---------------------------------------------------------
   CARD
--------------------------------------------------------- */

.cg-student-card {
    position: relative;
    overflow: hidden;
    background: #ffffff;
    border: 1px solid #dce8f7;
    border-radius: 16px;
    box-shadow: 0 5px 22px rgba(30, 76, 130, 0.07);
    transition:
        transform 0.25s ease,
        box-shadow 0.25s ease,
        border-color 0.25s ease;
}

.cg-student-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: #1769e0;
}

.cg-student-card:hover {
    transform: translateY(-5px);
    border-color: #b9d4f5;
    box-shadow: 0 15px 38px rgba(30, 76, 130, 0.13);
}

/* ---------------------------------------------------------
   STUDENT TOP
--------------------------------------------------------- */

.cg-student-top {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 25px 24px 20px;
}

.cg-student-image-wrap {
    width: 78px;
    height: 78px;
    flex: 0 0 78px;
    overflow: hidden;
    border-radius: 50%;
    background: #edf4fc;
    border: 3px solid #ffffff;
    box-shadow:
        0 0 0 1px #dce8f7,
        0 5px 14px rgba(23, 74, 130, 0.10);
}

.cg-student-image {
    width: 100%;
    height: 100%;
    display: block;
    object-fit: cover;
}

.cg-student-name {
    margin: 0 0 7px;
    color: #102a43;
    font-size: 18px;
    line-height: 1.35;
    font-weight: 750;
}

.cg-student-course {
    display: inline-block;
    color: #1769e0;
    font-size: 13px;
    line-height: 1.4;
    font-weight: 700;
}

/* ---------------------------------------------------------
   DETAILS
--------------------------------------------------------- */

.cg-student-details {
    padding: 4px 24px 18px;
}

.cg-student-detail {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 13px 0;
    border-bottom: 1px solid #edf2f7;
}

.cg-student-detail:last-child {
    border-bottom: 0;
}

.cg-detail-icon {
    width: 22px;
    flex: 0 0 22px;
    color: #1769e0;
    font-size: 14px;
    line-height: 22px;
    text-align: center;
}

.cg-detail-content {
    min-width: 0;
}

.cg-detail-label {
    display: block;
    margin-bottom: 3px;
    color: #8a9bb0;
    font-size: 10px;
    line-height: 1.3;
    text-transform: uppercase;
    letter-spacing: 0.7px;
    font-weight: 700;
}

.cg-detail-value {
    display: block;
    color: #34495e;
    font-size: 14px;
    line-height: 1.5;
    font-weight: 600;
    word-break: break-word;
}

/* ---------------------------------------------------------
   SALARY / PACKAGE
--------------------------------------------------------- */

.cg-student-salary {
    margin: 0 24px 24px;
    padding: 15px 17px;
    border-radius: 10px;
    background: #eef6ff;
    border: 1px solid #d5e8ff;
}

.cg-student-salary-label {
    display: block;
    margin-bottom: 4px;
    color: #66809e;
    font-size: 10px;
    line-height: 1.3;
    text-transform: uppercase;
    letter-spacing: 0.7px;
    font-weight: 700;
}

.cg-student-salary-value {
    display: block;
    color: #125dcc;
    font-size: 17px;
    line-height: 1.45;
    font-weight: 800;
}

/* ---------------------------------------------------------
   LOADING
--------------------------------------------------------- */

.cg-students-loading {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    min-height: 150px;
    color: #62748a;
    font-size: 14px;
}

.cg-spinner {
    width: 22px;
    height: 22px;
    border: 3px solid #dce8f7;
    border-top-color: #1769e0;
    border-radius: 50%;
    animation: cgSpin 0.7s linear infinite;
}

@keyframes cgSpin {
    to {
        transform: rotate(360deg);
    }
}

/* ---------------------------------------------------------
   ERROR
--------------------------------------------------------- */

.cg-students-error {
    padding: 20px;
    color: #b42318;
    background: #fff4f2;
    border: 1px solid #fecdca;
    border-radius: 10px;
    text-align: center;
}

/* ---------------------------------------------------------
   LOAD MORE BUTTON
--------------------------------------------------------- */

.cg-students-load-more-wrap {
    margin-top: 42px;
    text-align: center;
}

.cg-students-load-more {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 190px;
    padding: 13px 25px;
    border: 1px solid #1769e0;
    border-radius: 7px;
    background: #1769e0;
    color: #ffffff;
    font-size: 14px;
    line-height: 1.4;
    font-weight: 700;
    cursor: pointer;
    transition:
        background 0.2s ease,
        border-color 0.2s ease,
        transform 0.2s ease,
        box-shadow 0.2s ease;
}

.cg-students-load-more:hover {
    background: #125dcc;
    border-color: #125dcc;
    color: #ffffff;
    transform: translateY(-2px);
    box-shadow: 0 7px 18px rgba(23, 105, 224, 0.22);
}

.cg-students-load-more:disabled {
    opacity: 0.65;
    cursor: not-allowed;
    transform: none;
}

/* ---------------------------------------------------------
   TABLET
--------------------------------------------------------- */

@media (max-width: 991px) {

    .cg-placed-students-section {
        padding: 70px 20px;
    }

    .cg-students-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .cg-placed-header h2 {
        font-size: 36px;
    }
}

/* ---------------------------------------------------------
   MOBILE
--------------------------------------------------------- */

@media (max-width: 640px) {

    .cg-placed-students-section {
        padding: 55px 15px;
    }

    .cg-placed-header {
        margin-bottom: 35px;
    }

    .cg-placed-header h2 {
        font-size: 29px;
        letter-spacing: -0.3px;
    }

    .cg-placed-header p {
        font-size: 15px;
        line-height: 1.65;
    }

    .cg-students-grid {
        grid-template-columns: 1fr;
        gap: 18px;
    }

    .cg-student-top {
        padding: 22px 20px 18px;
    }

    .cg-student-details {
        padding-left: 20px;
        padding-right: 20px;
    }

    .cg-student-salary {
        margin-left: 20px;
        margin-right: 20px;
    }
}
</style>
<script type="lazyJs">
        document.addEventListener('DOMContentLoaded', function () {

            const section = document.getElementById('cg-placed-students');

            if (!section) {
                return;
            }

            const grid = section.querySelector('.cg-students-grid');
            const loading = section.querySelector('.cg-students-loading');
            const error = section.querySelector('.cg-students-error');
            const loadMoreWrap = section.querySelector('.cg-students-load-more-wrap');
            const loadMoreButton = section.querySelector('.cg-students-load-more');

            const apiUrl = grid.dataset.api;
            const limit = parseInt(grid.dataset.limit, 10) || 9;

            let currentPage = 1;
            let totalPages = 1;
            let isLoading = false;

            /*
             * Escape HTML to protect against unexpected API content.
             */
            function escapeHtml(value) {

                if (value === null || value === undefined) {
                    return '';
                }

                const div = document.createElement('div');
                div.textContent = String(value);

                return div.innerHTML;
            }

            /*
             * Format date.
             */
            function formatDate(dateString) {

                if (!dateString) {
                    return '';
                }

                const date = new Date(dateString);

                if (isNaN(date.getTime())) {
                    return '';
                }

                return date.toLocaleDateString('en-IN', {
                    day: '2-digit',
                    month: 'short',
                    year: 'numeric'
                });
            }

            /*
             * Default student image.
             */
            const fallbackImage =
                'data:image/svg+xml;charset=UTF-8,' +
                encodeURIComponent(`
                <svg xmlns="http://www.w3.org/2000/svg"
                     width="200"
                     height="200"
                     viewBox="0 0 200 200">

                    <rect width="200"
                          height="200"
                          fill="#f3f5f7"/>

                    <circle cx="100"
                            cy="78"
                            r="35"
                            fill="#cbd1d9"/>

                    <path d="M40 180
                             C40 135 70 115 100 115
                             C130 115 160 135 160 180Z"
                          fill="#cbd1d9"/>
                </svg>
            `);

            /*
             * Create student card.
             */
            function createStudentCard(student) {

                const image = student.profile_image
                    ? student.profile_image
                    : fallbackImage;

                const name = escapeHtml(student.name || 'Student');
                const college = escapeHtml(student.college || '—');
                const company = escapeHtml(student.company || '—');
                const salary = escapeHtml(student.salary || '—');
                const course = escapeHtml(student.course || '—');
                const placedDate = formatDate(student.placed_date);

                return `
                <article class="cg-student-card">

                    <div class="cg-student-top">

                        <div class="cg-student-image-wrap">
                            <img decoding="async"
                                class="cg-student-image"
                                src="${escapeHtml(image)}"
                                alt="${name}"
                                loading="lazy"
                                onerror="this.onerror=null;this.src='${fallbackImage}'"
                            >
                        </div>

                        <div>

                            <h3 class="cg-student-name">
                                ${name}
                            </h3>

                            <span class="cg-student-course">
                                ${course}
                            </span>

                        </div>

                    </div>

                    <div class="cg-student-details">

                        <div class="cg-student-detail">

                            <span class="cg-detail-icon">
                                🏢
                            </span>

                            <div class="cg-detail-content">

                                <span class="cg-detail-label">
                                    Company
                                </span>

                                <span class="cg-detail-value">
                                    ${company}
                                </span>

                            </div>

                        </div>

                        <div class="cg-student-detail">

                            <span class="cg-detail-icon">
                                🎓
                            </span>

                            <div class="cg-detail-content">

                                <span class="cg-detail-label">
                                    College
                                </span>

                                <span class="cg-detail-value">
                                    ${college}
                                </span>

                            </div>

                        </div>

                        ${placedDate
                    ? `
                                <div class="cg-student-detail">

                                    <span class="cg-detail-icon">
                                        📅
                                    </span>

                                    <div class="cg-detail-content">

                                        <span class="cg-detail-label">
                                            Placed
                                        </span>

                                        <span class="cg-detail-value">
                                            ${escapeHtml(placedDate)}
                                        </span>

                                    </div>

                                </div>
                            `
                    : ''
                }

                    </div>

                    <div class="cg-student-salary">

                        <span class="cg-student-salary-label">
                            Salary / Package
                        </span>

                        <span class="cg-student-salary-value">
                            ${salary}
                        </span>

                    </div>

                </article>
            `;
            }

            /*
             * Load students.
             */
            async function loadStudents(page = 1, append = false) {

                if (isLoading) {
                    return;
                }

                isLoading = true;

                error.style.display = 'none';

                if (!append) {
                    loading.style.display = 'flex';
                } else {
                    loadMoreButton.disabled = true;
                    loadMoreButton.textContent = 'Loading...';
                }

                try {

                    // const url =
                    //     apiUrl +
                    //     '?page=' +
                    //     encodeURIComponent(page) +
                    //     '&limit=' +
                    //     encodeURIComponent(limit);
                    
                    const url = new URL(apiUrl);

                    url.searchParams.set('page', page);
                    url.searchParams.set('limit', limit);

                    const finalUrl = url.toString();

                    const response = await fetch(finalUrl, {
                        method: 'GET',
                        headers: {
                            'Accept': 'application/json'
                        }
                    });

                    if (!response.ok) {
                        throw new Error(
                            'API request failed: ' + response.status
                        );
                    }

                    const data = await response.json();

                    if (
                        !data ||
                        !Array.isArray(data.students)
                    ) {
                        throw new Error('Invalid API response');
                    }

                    totalPages = parseInt(data.totalPages, 10) || 1;

                    if (!append) {
                        grid.innerHTML = '';
                    }

                    // Display only students whose salary is available.
                    const filteredStudents = data.students.filter(function (student) {
                        return (
                            student.salary !== null &&
                            student.salary !== undefined &&
                            String(student.salary).trim() !== ''
                        );
                    });

                    filteredStudents.forEach(function (student) {
                        grid.insertAdjacentHTML(
                            'beforeend',
                            createStudentCard(student)
                        );
                    });

                    currentPage = page;

                    /*
                     * Show/hide load more button.
                     */
                    if (currentPage < totalPages) {

                        loadMoreWrap.style.display = 'block';

                        loadMoreButton.disabled = false;
                        loadMoreButton.textContent =
                            'Load More Students';

                    } else {

                        loadMoreWrap.style.display = 'none';

                    }

                } catch (err) {

                    console.error(
                        'Codegnan placed students error:',
                        err
                    );

                    if (!append) {
                        grid.innerHTML = '';
                        error.style.display = 'block';
                    }

                } finally {

                    isLoading = false;

                    loading.style.display = 'none';

                    if (loadMoreButton) {
                        loadMoreButton.disabled = false;

                        if (currentPage < totalPages) {
                            loadMoreButton.textContent =
                                'Load More Students';
                        }
                    }

                }
            }

            /*
             * Load next page.
             */
            loadMoreButton.addEventListener(
                'click',
                function () {

                    if (currentPage < totalPages) {

                        loadStudents(
                            currentPage + 1,
                            true
                        );

                    }

                }
            );

            /*
             * Initial load.
             */
            loadStudents(1, false);

        });
    </script>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-93ccfad e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="93ccfad">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-2cd5624 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2cd5624" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Our Collaborations</h2> </div>
</div>
<div class="elementor-element elementor-element-2520816 elementor-widget elementor-widget-image-carousel" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2520816" data-settings='{"slides_to_show":"10","navigation":"none","image_spacing_custom":{"unit":"px","size":40,"sizes":[]},"slides_to_show_mobile":"3","image_spacing_custom_mobile":{"unit":"px","size":20,"sizes":[]},"slides_to_show_tablet":"6","autoplay_speed":100,"speed":3000,"autoplay":"yes","pause_on_hover":"yes","pause_on_interaction":"yes","infinite":"yes","image_spacing_custom_tablet":{"unit":"px","size":"","sizes":[]}}' data-widget_type="image-carousel.default">
<div class="elementor-widget-container" data-bglz="1">
<div aria-label="Image Carousel" aria-roledescription="carousel" class="elementor-image-carousel-wrapper swiper" data-bglz="1" dir="ltr" role="region">
<div aria-live="off" class="elementor-image-carousel swiper-wrapper" data-bglz="1">
<div aria-label="1 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="Nalanda Educational Institutions" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/image-24.pngw3.webp" width="200"/></figure></div><div aria-label="2 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="KITS logo" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-106.pngw3.webp" width="200"/></figure></div><div aria-label="3 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="SIR C R Reddy college of engineering - logo" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-105.pngw3.webp" width="204"/></figure></div><div aria-label="4 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="Siddhartha engineering college-logo" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-104.pngw3.webp" width="201"/></figure></div><div aria-label="5 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="NRI - logo" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-103.pngw3.webp" width="200"/></figure></div><div aria-label="6 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="MLRIT-logo" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-113.pngw3.webp" width="202"/></figure></div><div aria-label="7 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="DIET - logo" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-101.pngw3.webp" width="200"/></figure></div><div aria-label="8 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="Siddhartha college of arts and science-logo" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-100.pngw3.webp" width="200"/></figure></div><div aria-label="9 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt='University emblem with the motto "Tamasoma Jyotirgamaya"' class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-99.pngw3.webp" width="203"/></figure></div><div aria-label="10 of 10" aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group"><figure class="swiper-slide-inner"><img alt="Chaitanya bharathi institute of technology-logo" class="swiper-slide-image" decoding="async" height="200" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Frame-98.pngw3.webp" width="199"/></figure></div> </div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-975b768 e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="975b768">
<div class="elementor-element elementor-element-fe18c9e elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="fe18c9e" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"> <div class="elementor elementor-28146" data-bglz="1" data-elementor-id="28146" data-elementor-post-type="elementor_library" data-elementor-type="container">
<div class="elementor-element elementor-element-070c1cd e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="070c1cd" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-4b8db89 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4b8db89" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Your Journey</h2> </div>
</div>
<div class="elementor-element elementor-element-d7b917a elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d7b917a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Your Journey At Codegnan</h2> </div>
</div>
<div class="elementor-element elementor-element-a04e25f elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a04e25f" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Daily Practice, hands-on real-time projects and consistent feedback – your growth depends on the energy and effort you bring in every single day.</p> </div>
</div>
<div class="elementor-element elementor-element-2c267d5 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2c267d5">
<div class="elementor-element elementor-element-f0dd8fd e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f0dd8fd">
<div class="elementor-element elementor-element-a48d2dc elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a48d2dc" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Sairam Uppugundla - Codegnan Mentor" class="attachment-large size-large wp-image-30440" decoding="async" height="690" loading="lazy" sizes="(max-width: 785px) 100vw, 785px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/04/cg-mentor.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/04/cg-mentor.pngw3.webp 785w, https://codegnan.com/wp-content/w3-webp/uploads/2026/04/cg-mentor-300x264.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/04/cg-mentor-768x675.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/04/cg-mentor-595xh.pngw3.webp 595w" width="785"/> </div>
</div>
</div>
<div class="elementor-element elementor-element-fde7456 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="fde7456">
<div class="elementor-element elementor-element-57f26c0 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="57f26c0" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/760a0ef2e1e3db77d2b6a1c2dad7f610.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='24'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="24"/> </span>
<span class="elementor-icon-list-text">First  Class</span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/5f3f1d245014f09cabe8b7bdf3daa209.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='24'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="24"/> </span>
<span class="elementor-icon-list-text">Daily Practice &amp; Weekly Challenges</span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/be162f2b810b57d40d7a1338ce15a815.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='24'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="24"/> </span>
<span class="elementor-icon-list-text">Real-World Projects</span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/ea361438645b1e0e12ef55d091359040.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='24'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="24"/> </span>
<span class="elementor-icon-list-text">Career Readiness Review</span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/d12824ad834819f88e483a361602fe68.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='24'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="24"/> </span>
<span class="elementor-icon-list-text">Placement Support</span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/5bb62eacdf5143ca00f267cba1916b42.svg" height="24" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='24'%20height='24'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="24"/> </span>
<span class="elementor-icon-list-text">Interviews &amp; Offers</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-c8583f2 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c8583f2" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Vertical Line" class="attachment-large size-large wp-image-30448" decoding="async" height="614" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/04/Frame-1984078516.pngw3.webp" width="24"/> </div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-4cb56dc elementor-align-center elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4cb56dc" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-phone-alt"></i> </span>
<span class="elementor-button-text">Request Call</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-dbd75bb e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="dbd75bb">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-04ff593 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="04ff593">
<div class="elementor-element elementor-element-f0812ab elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f0812ab" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Media</h2> </div>
</div>
<div class="elementor-element elementor-element-89aafb5 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="89aafb5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Real Stories of Success - From Learning to Earning with Codegnan</h2> </div>
</div>
<div class="elementor-element elementor-element-cfc3e44 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="cfc3e44" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>At Codegnan, we celebrate the journey of our students who transformed their skills into successful careers. <br/>Watch how our learners overcame challenges, mastered in-demand technologies, and landed their dream jobs — even during the toughest times.</p> </div>
</div>
</div>
<div class="elementor-element elementor-element-5d6f970 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="5d6f970">
<div class="elementor-element elementor-element-effde39 elementor-widget elementor-widget-video" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="effde39" data-settings='{"youtube_url":"https:\/\/www.youtube.com\/embed\/KTeSdis-_gw","video_type":"youtube","controls":"yes"}' data-widget_type="video.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-wrapper elementor-open-inline" data-bglz="1">
<div class="elementor-video" data-bglz="1"></div> </div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-fb3aa78 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="fb3aa78">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-059a1a9 elementor-skin-carousel elementor-arrows-yes elementor-pagination-type-bullets elementor-pagination-position-outside elementor-widget elementor-widget-media-carousel" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="059a1a9" data-settings='{"autoplay_speed":3000,"slides_per_view":"4","skin":"carousel","effect":"slide","show_arrows":"yes","pagination":"bullets","speed":500,"autoplay":"yes","loop":"yes","pause_on_hover":"yes","pause_on_interaction":"yes","space_between":{"unit":"px","size":10,"sizes":[]},"space_between_tablet":{"unit":"px","size":10,"sizes":[]},"space_between_mobile":{"unit":"px","size":10,"sizes":[]}}' data-widget_type="media-carousel.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-swiper" data-bglz="1">
<div aria-label="Slides" aria-roledescription="carousel" class="elementor-main-swiper swiper" data-bglz="1" role="region">
<div class="swiper-wrapper" data-bglz="1">
<div aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group">
<a data-e-action-hash="#elementor-action%3Aaction%3Dlightbox%26settings%3DeyJpZCI6NDExMzEsInVybCI6Imh0dHBzOlwvXC9jb2RlZ25hbi5jb21cL3dwLWNvbnRlbnRcL3VwbG9hZHNcLzIwMjZcLzA1XC9ob3ctc2hlLWNyYWNrZWQtNS41TFBBLWluLTNtb250aHMuanBnIiwic2xpZGVzaG93IjoiMDU5YTFhOSJ9" data-elementor-lightbox-description="Codegnan success story: How she cracked a 5.5 LPA package in 3 months." data-elementor-lightbox-slideshow="059a1a9" data-elementor-lightbox-title="how-she-cracked-5.5LPA-in-3months" data-elementor-lightbox-video="https://www.youtube.com/embed/KTeSdis-_gw?feature=oembed&amp;autoplay=1&amp;rel=0&amp;controls=0" data-elementor-open-lightbox="yes" href="https://codegnan.com/wp-content/uploads/2026/05/how-she-cracked-5.5LPA-in-3months.jpg"> <div aria-label="Codegnan success story: How she cracked a 5.5 LPA package in 3 months." class="elementor-carousel-image" data-bglz="1" role="img" style="background-image: url('https://codegnan.com/wp-content/w3-webp/uploads/2026/05/how-she-cracked-5.5LPA-in-3months-595xh.jpgw3.webp')">
<div class="elementor-custom-embed-play" data-bglz="1">
<i aria-hidden="true" class="eicon-play"></i> <span class="elementor-screen-only">Play</span>
</div>
</div>
</a> </div>
<div aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group">
<a data-e-action-hash="#elementor-action%3Aaction%3Dlightbox%26settings%3DeyJpZCI6MjQyMDIsInVybCI6Imh0dHBzOlwvXC9jb2RlZ25hbi5jb21cL3dwLWNvbnRlbnRcL3VwbG9hZHNcLzIwMjVcLzExXC9XcE1RZmJYVnZtOC1IRC5qcGciLCJzbGlkZXNob3ciOiIwNTlhMWE5In0%3D" data-elementor-lightbox-slideshow="059a1a9" data-elementor-lightbox-title="How she cracked 2.5LPA in 3 months" data-elementor-lightbox-video="https://www.youtube.com/embed/WpMQfbXVvm8?feature=oembed&amp;autoplay=1&amp;rel=0&amp;controls=0" data-elementor-open-lightbox="yes" href="https://codegnan.com/wp-content/uploads/2025/11/WpMQfbXVvm8-HD.jpg"> <div aria-label="How she cracked 2.5LPA in 3 months" class="elementor-carousel-image" data-bglz="1" role="img" style="background-image: url('https://codegnan.com/wp-content/w3-webp/uploads/2025/11/WpMQfbXVvm8-HD-595xh.jpgw3.webp')">
<div class="elementor-custom-embed-play" data-bglz="1">
<i aria-hidden="true" class="eicon-play"></i> <span class="elementor-screen-only">Play</span>
</div>
</div>
</a> </div>
<div aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group">
<a data-e-action-hash="#elementor-action%3Aaction%3Dlightbox%26settings%3DeyJpZCI6NDExMzAsInVybCI6Imh0dHBzOlwvXC9jb2RlZ25hbi5jb21cL3dwLWNvbnRlbnRcL3VwbG9hZHNcLzIwMjZcLzA1XC9ob3ctdG8tY3JhY2tlZC01TFBBLWluLTQtbW9udGhzLmpwZyIsInNsaWRlc2hvdyI6IjA1OWExYTkifQ%3D%3D" data-elementor-lightbox-description="Codegnan success story: How she cracked a 5LPA package in 4 months." data-elementor-lightbox-slideshow="059a1a9" data-elementor-lightbox-title="how-to-cracked-5LPA-in-4-months" data-elementor-lightbox-video="https://www.youtube.com/embed/qZ2ahDRYdyo?feature=oembed&amp;autoplay=1&amp;rel=0&amp;controls=0" data-elementor-open-lightbox="yes" href="https://codegnan.com/wp-content/uploads/2026/05/how-to-cracked-5LPA-in-4-months.jpg"> <div aria-label="Codegnan success story: How she cracked a 5LPA package in 4 months." class="elementor-carousel-image" data-bglz="1" role="img" style="background-image: url('https://codegnan.com/wp-content/w3-webp/uploads/2026/05/how-to-cracked-5LPA-in-4-months-595xh.jpgw3.webp')">
<div class="elementor-custom-embed-play" data-bglz="1">
<i aria-hidden="true" class="eicon-play"></i> <span class="elementor-screen-only">Play</span>
</div>
</div>
</a> </div>
<div aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group">
<a data-e-action-hash="#elementor-action%3Aaction%3Dlightbox%26settings%3DeyJpZCI6MjQyMDQsInVybCI6Imh0dHBzOlwvXC9jb2RlZ25hbi5jb21cL3dwLWNvbnRlbnRcL3VwbG9hZHNcLzIwMjVcLzExXC9qMmJTX01JeFZ1Zy1IRC5qcGciLCJzbGlkZXNob3ciOiIwNTlhMWE5In0%3D" data-elementor-lightbox-slideshow="059a1a9" data-elementor-lightbox-title="How he cracked 5LPA in 4 months" data-elementor-lightbox-video="https://www.youtube.com/embed/j2bS_MIxVug?feature=oembed&amp;autoplay=1&amp;rel=0&amp;controls=0" data-elementor-open-lightbox="yes" href="https://codegnan.com/wp-content/uploads/2025/11/j2bS_MIxVug-HD.jpg"> <div aria-label="How he cracked 5LPA in 4 months" class="elementor-carousel-image" data-bglz="1" role="img" style="background-image: url('https://codegnan.com/wp-content/w3-webp/uploads/2025/11/j2bS_MIxVug-HD-595xh.jpgw3.webp')">
<div class="elementor-custom-embed-play" data-bglz="1">
<i aria-hidden="true" class="eicon-play"></i> <span class="elementor-screen-only">Play</span>
</div>
</div>
</a> </div>
<div aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group">
<a data-e-action-hash="#elementor-action%3Aaction%3Dlightbox%26settings%3DeyJpZCI6NDExMjksInVybCI6Imh0dHBzOlwvXC9jb2RlZ25hbi5jb21cL3dwLWNvbnRlbnRcL3VwbG9hZHNcLzIwMjZcLzA1XC9ob3ctdG8tY3JhY2stNExBUC1pbi00LW1vbnRocy5qcGciLCJzbGlkZXNob3ciOiIwNTlhMWE5In0%3D" data-elementor-lightbox-description="Codegnan success story: How she cracked a 4LPA package in 4 months." data-elementor-lightbox-slideshow="059a1a9" data-elementor-lightbox-title="how-to-crack-4LAP-in-4-months" data-elementor-lightbox-video="https://www.youtube.com/embed/vemRDQ1Oxr0?feature=oembed&amp;autoplay=1&amp;rel=0&amp;controls=0" data-elementor-open-lightbox="yes" href="https://codegnan.com/wp-content/uploads/2026/05/how-to-crack-4LAP-in-4-months.jpg"> <div aria-label="Codegnan success story: How she cracked a 4LPA package in 4 months." class="elementor-carousel-image" data-bglz="1" role="img" style="background-image: url('https://codegnan.com/wp-content/w3-webp/uploads/2026/05/how-to-crack-4LAP-in-4-months-595xh.jpgw3.webp')">
<div class="elementor-custom-embed-play" data-bglz="1">
<i aria-hidden="true" class="eicon-play"></i> <span class="elementor-screen-only">Play</span>
</div>
</div>
</a> </div>
<div aria-roledescription="slide" class="swiper-slide" data-bglz="1" role="group">
<a data-e-action-hash="#elementor-action%3Aaction%3Dlightbox%26settings%3DeyJpZCI6NDExNTMsInVybCI6Imh0dHBzOlwvXC9jb2RlZ25hbi5jb21cL3dwLWNvbnRlbnRcL3VwbG9hZHNcLzIwMjZcLzA1XC9jcmFja2VkLTRMUEEtaW4tMS1tb250aC5qcGciLCJzbGlkZXNob3ciOiIwNTlhMWE5In0%3D" data-elementor-lightbox-description="Codegnan success story: How she cracked a 4 LPA package in 1 month." data-elementor-lightbox-slideshow="059a1a9" data-elementor-lightbox-title="cracked-4LPA-in-1-month" data-elementor-lightbox-video="https://www.youtube.com/embed/k0Vl05F3rMI?feature=oembed&amp;autoplay=1&amp;rel=0&amp;controls=0" data-elementor-open-lightbox="yes" href="https://codegnan.com/wp-content/uploads/2026/05/cracked-4LPA-in-1-month.jpg"> <div aria-label="Codegnan success story: How she cracked a 4 LPA package in 1 month." class="elementor-carousel-image" data-bglz="1" role="img" style="background-image: url('https://codegnan.com/wp-content/w3-webp/uploads/2026/05/cracked-4LPA-in-1-month-595xh.jpgw3.webp')">
<div class="elementor-custom-embed-play" data-bglz="1">
<i aria-hidden="true" class="eicon-play"></i> <span class="elementor-screen-only">Play</span>
</div>
</div>
</a> </div>
</div>
<div aria-label="Previous" class="elementor-swiper-button elementor-swiper-button-prev" data-bglz="1" role="button" tabindex="0">
<i aria-hidden="true" class="eicon-chevron-left"></i> </div>
<div aria-label="Next" class="elementor-swiper-button elementor-swiper-button-next" data-bglz="1" role="button" tabindex="0">
<i aria-hidden="true" class="eicon-chevron-right"></i> </div>
<div class="swiper-pagination" data-bglz="1"></div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-8f1203b e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="8f1203b">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-8a311ab elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8a311ab" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Our Premium LMS Dashboard</h2> </div>
</div>
<div class="elementor-element elementor-element-797332f elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="797332f" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Experience the Codegnan Dashboard</h2> </div>
</div>
<div class="elementor-element elementor-element-cb5cd47 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="cb5cd47" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
									Explore our features and discover how our comprehensive <br/>learning platform transforms students into industry-ready professionals.								</div>
</div>
<div class="elementor-element elementor-element-d99d179 elementor-align-center elementor-widget elementor-widget-lottie" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d99d179" data-settings='{"source_json":{"url":"https:\/\/codegnan.com\/wp-content\/uploads\/2026\/03\/Login.json","id":26793,"size":"","alt":"","source":"library"},"source":"media_file","caption_source":"none","link_to":"none","trigger":"arriving_to_viewport","viewport":{"unit":"%","size":"","sizes":{"start":0,"end":100}},"play_speed":{"unit":"px","size":1,"sizes":[]},"start_point":{"unit":"%","size":0,"sizes":[]},"end_point":{"unit":"%","size":100,"sizes":[]},"renderer":"svg"}' data-widget_type="lottie.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="e-lottie__container" data-bglz="1"><div class="e-lottie__animation" data-bglz="1"></div></div> </div>
</div>
<div class="elementor-element elementor-element-de6b350 elementor-align-center elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="de6b350" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://www.placements.codegnan.com/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Know More</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-00ffbb4 e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="00ffbb4">
<div class="elementor-element elementor-element-6f07778 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6f07778" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">LATEST INSIGHTS</h2> </div>
</div>
<div class="elementor-element elementor-element-0426fd1 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="0426fd1" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Explore Our Latest <span>Tech</span> Blogs</h2> </div>
</div>
<div class="elementor-element elementor-element-bd94559 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bd94559" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Stay updated with tutorials, career guidance, interview tips, programming concepts, AI<br/>trends, and industry insights written by our mentors.</p> </div>
</div>
<div class="elementor-element elementor-element-bbd6b90 elementor-widget elementor-widget-loop-carousel" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bbd6b90" data-settings='{"template_id":"50287","slides_to_show":"4","_skin":"post","slides_to_show_tablet":"2","slides_to_show_mobile":"1","slides_to_scroll":"1","edit_handle_selector":".elementor-loop-container","autoplay":"yes","autoplay_speed":5000,"pause_on_hover":"yes","pause_on_interaction":"yes","infinite":"yes","speed":500,"offset_sides":"none","image_spacing_custom":{"unit":"px","size":10,"sizes":[]},"image_spacing_custom_tablet":{"unit":"px","size":"","sizes":[]},"image_spacing_custom_mobile":{"unit":"px","size":"","sizes":[]}}' data-widget_type="loop-carousel.post">
<div class="elementor-widget-container" data-bglz="1">
<div class="swiper elementor-loop-container elementor-grid" data-bglz="1" dir="ltr" role="list">
<div aria-live="off" class="swiper-wrapper" data-bglz="1">
<style id="loop-50287">.elementor-widget-theme-post-featured-image .widget-image-caption{color:var( --e-global-color-text );font-family:var( --e-global-typography-text-font-family ), Sans-serif;font-weight:var( --e-global-typography-text-font-weight );}.elementor-50287 .elementor-element.elementor-element-e1434ba img{height:200px;object-fit:cover;object-position:center center;}.elementor-50287 .elementor-element.elementor-element-77ebdab{--display:flex;--flex-direction:column;--container-widget-width:100%;--container-widget-height:initial;--container-widget-flex-grow:0;--container-widget-align-self:initial;--flex-wrap-mobile:wrap;--justify-content:space-between;}.elementor-50287 .elementor-element.elementor-element-e8ffa51{--display:flex;}.elementor-widget-post-info .elementor-icon-list-item:not(:last-child):after{border-color:var( --e-global-color-text );}.elementor-widget-post-info .elementor-icon-list-icon i{color:var( --e-global-color-primary );}.elementor-widget-post-info .elementor-icon-list-icon svg{fill:var( --e-global-color-primary );}.elementor-widget-post-info .elementor-icon-list-text, .elementor-widget-post-info .elementor-icon-list-text a{color:var( --e-global-color-secondary );}.elementor-widget-post-info .elementor-icon-list-item{font-family:var( --e-global-typography-text-font-family ), Sans-serif;font-weight:var( --e-global-typography-text-font-weight );}.elementor-50287 .elementor-element.elementor-element-22af9d6 > .elementor-widget-container{background-color:#DAE2FF;padding:0px 20px 0px 20px;border-radius:20px 20px 20px 20px;}.elementor-50287 .elementor-element.elementor-element-22af9d6.elementor-element{--align-self:flex-start;}.elementor-50287 .elementor-element.elementor-element-22af9d6 .elementor-icon-list-icon{width:14px;}.elementor-50287 .elementor-element.elementor-element-22af9d6 .elementor-icon-list-icon i{font-size:14px;}.elementor-50287 .elementor-element.elementor-element-22af9d6 .elementor-icon-list-icon svg{--e-icon-list-icon-size:14px;}.elementor-50287 .elementor-element.elementor-element-22af9d6 .elementor-icon-list-text, .elementor-50287 .elementor-element.elementor-element-22af9d6 .elementor-icon-list-text a{color:#003D9B;}.elementor-50287 .elementor-element.elementor-element-22af9d6 .elementor-icon-list-item{font-family:"Inter", Sans-serif;font-weight:600;}.elementor-widget-theme-post-title .elementor-heading-title{font-family:var( --e-global-typography-primary-font-family ), Sans-serif;font-weight:var( --e-global-typography-primary-font-weight );color:var( --e-global-color-primary );}.elementor-50287 .elementor-element.elementor-element-5dd1bcf .elementor-heading-title{font-family:"Inter", Sans-serif;font-size:18px;font-weight:600;color:#141B2B;}.elementor-widget-theme-post-excerpt .elementor-widget-container{font-family:var( --e-global-typography-text-font-family ), Sans-serif;font-weight:var( --e-global-typography-text-font-weight );color:var( --e-global-color-text );}.elementor-50287 .elementor-element.elementor-element-bde68d4{--display:flex;}.elementor-widget-divider{--divider-color:var( --e-global-color-secondary );}.elementor-widget-divider .elementor-divider__text{color:var( --e-global-color-secondary );font-family:var( --e-global-typography-secondary-font-family ), Sans-serif;font-weight:var( --e-global-typography-secondary-font-weight );}.elementor-widget-divider.elementor-view-stacked .elementor-icon{background-color:var( --e-global-color-secondary );}.elementor-widget-divider.elementor-view-framed .elementor-icon, .elementor-widget-divider.elementor-view-default .elementor-icon{color:var( --e-global-color-secondary );border-color:var( --e-global-color-secondary );}.elementor-widget-divider.elementor-view-framed .elementor-icon, .elementor-widget-divider.elementor-view-default .elementor-icon svg{fill:var( --e-global-color-secondary );}.elementor-50287 .elementor-element.elementor-element-152b113{--divider-border-style:solid;--divider-color:#E5E7EB;--divider-border-width:2px;}.elementor-50287 .elementor-element.elementor-element-152b113 .elementor-divider-separator{width:100%;}.elementor-50287 .elementor-element.elementor-element-bb782c4{--display:flex;--flex-direction:row;--container-widget-width:calc( ( 1 - var( --container-widget-flex-grow ) ) * 100% );--container-widget-height:100%;--container-widget-flex-grow:1;--container-widget-align-self:stretch;--flex-wrap-mobile:wrap;--justify-content:space-between;--align-items:center;--padding-top:0px;--padding-bottom:0px;--padding-left:0px;--padding-right:0px;}.elementor-50287 .elementor-element.elementor-element-88a9130 .elementor-icon-list-icon{width:14px;}.elementor-50287 .elementor-element.elementor-element-88a9130 .elementor-icon-list-icon i{font-size:14px;}.elementor-50287 .elementor-element.elementor-element-88a9130 .elementor-icon-list-icon svg{--e-icon-list-icon-size:14px;}.elementor-50287 .elementor-element.elementor-element-88a9130 .elementor-icon-list-text, .elementor-50287 .elementor-element.elementor-element-88a9130 .elementor-icon-list-text a{color:#434654;}.elementor-widget-button .elementor-button{background-color:var( --e-global-color-accent );font-family:var( --e-global-typography-accent-font-family ), Sans-serif;font-weight:var( --e-global-typography-accent-font-weight );}.elementor-50287 .elementor-element.elementor-element-7a50761 .elementor-button{background-color:#53586200;font-family:"Inter", Sans-serif;font-weight:600;fill:#2563EB;color:#2563EB;}.elementor-50287 .elementor-element.elementor-element-7a50761 .elementor-button-content-wrapper{flex-direction:row-reverse;}</style> <div aria-roledescription="slide" class="elementor elementor-50287 swiper-slide e-loop-item e-loop-item-55204 post-55204 blogs type-blogs status-publish has-post-thumbnail hentry category-react-js tag-frontend-development tag-interview-preparation tag-javascript tag-mern-stack tag-react-coding-questions tag-react-developer-jobs tag-react-hooks tag-react-interview-questions tag-react-js tag-web-development" data-bglz="1" data-custom-edit-handle="1" data-elementor-id="50287" data-elementor-post-type="elementor_library" data-elementor-type="loop-item" role="group">
<div class="elementor-element elementor-element-b6ff975 e-con e-atomic-element e-flexbox-base e-default-div e-bd6d4d2" data-bglz="1" data-e-type="e-flexbox" data-element_type="e-flexbox" data-id="b6ff975" data-interaction-id="b6ff975">
<div class="elementor-element elementor-element-e1434ba elementor-widget elementor-widget-theme-post-featured-image elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e1434ba" data-widget_type="theme-post-featured-image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="https://codegnan.com/blogs/react-js-interview-questions/">
<img alt="React Interview Questions for Freshers" class="attachment-medium_large size-medium_large wp-image-55207" decoding="async" height="396" loading="lazy" sizes="(max-width: 768px) 100vw, 768px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/12/React-Interview-Questions-for-Freshers-768x396.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/12/React-Interview-Questions-for-Freshers-768x396.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/React-Interview-Questions-for-Freshers-300x155.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/React-Interview-Questions-for-Freshers-1024x528.pngw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/React-Interview-Questions-for-Freshers-1536x791.pngw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/React-Interview-Questions-for-Freshers-595xh.pngw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/React-Interview-Questions-for-Freshers.pngw3.webp 1747w" width="768"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-77ebdab e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="77ebdab">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-e8ffa51 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e8ffa51">
<div class="elementor-element elementor-element-22af9d6 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="22af9d6" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-c7b168c elementor-inline-item" itemprop="about">
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-terms">
<span class="elementor-post-info__terms-list">
<a class="elementor-post-info__terms-list-item" href="https://codegnan.com/category/react-js/">React JS</a> </span>
</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-5dd1bcf elementor-widget elementor-widget-theme-post-title elementor-page-title elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5dd1bcf" data-widget_type="theme-post-title.default">
<div class="elementor-widget-container" data-bglz="1">
<h3 class="elementor-heading-title elementor-size-default"><a href="https://codegnan.com/blogs/react-js-interview-questions/">React JS Interview Questions for Freshers (2027) with Coding Rounds</a></h3> </div>
</div>
<div class="elementor-element elementor-element-ec26b46 elementor-widget elementor-widget-theme-post-excerpt" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ec26b46" data-widget_type="theme-post-excerpt.default">
<div class="elementor-widget-container" data-bglz="1">
					Prepare for React interviews with questions for freshers, short answers, React Hooks examples, output-based questions and coding solutions....				</div>
</div>
</div>
<div class="elementor-element elementor-element-bde68d4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bde68d4">
<div class="elementor-element elementor-element-152b113 elementor-widget-divider--view-line elementor-widget elementor-widget-divider" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="152b113" data-widget_type="divider.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-divider" data-bglz="1">
<span class="elementor-divider-separator">
</span>
</div>
</div>
</div>
<div class="elementor-element elementor-element-bb782c4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bb782c4">
<div class="elementor-element elementor-element-88a9130 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="88a9130" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-92a703a elementor-inline-item" itemprop="datePublished">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-calendar"></i> </span>
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-date">
<time>December 18, 2026</time> </span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-7a50761 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7a50761" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://codegnan.com/blogs/react-js-interview-questions/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-arrow-right"></i> </span>
<span class="elementor-button-text">Know More</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div aria-roledescription="slide" class="elementor elementor-50287 swiper-slide e-loop-item e-loop-item-55145 post-55145 blogs type-blogs status-publish has-post-thumbnail hentry category-artificial-intelligence tag-generative-ai-interview-questions tag-rag-architecture-interview-questions tag-rag-interview-questions tag-rag-interview-questions-for-freshers tag-retrieval-augmented-generation-questions tag-vector-database-interview-questions" data-bglz="1" data-custom-edit-handle="1" data-elementor-id="50287" data-elementor-post-type="elementor_library" data-elementor-type="loop-item" role="group">
<div class="elementor-element elementor-element-b6ff975 e-con e-atomic-element e-flexbox-base e-default-div e-bd6d4d2" data-bglz="1" data-e-type="e-flexbox" data-element_type="e-flexbox" data-id="b6ff975" data-interaction-id="b6ff975">
<div class="elementor-element elementor-element-e1434ba elementor-widget elementor-widget-theme-post-featured-image elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e1434ba" data-widget_type="theme-post-featured-image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="https://codegnan.com/blogs/rag-interview-questions/">
<img alt="RAG Interview Prep" class="attachment-medium_large size-medium_large wp-image-55147" decoding="async" height="396" loading="lazy" sizes="(max-width: 768px) 100vw, 768px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/12/RAG-Interview-Prep_-Freshers-to-3-Years-768x396.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/12/RAG-Interview-Prep_-Freshers-to-3-Years-768x396.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/RAG-Interview-Prep_-Freshers-to-3-Years-300x155.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/RAG-Interview-Prep_-Freshers-to-3-Years-1024x528.pngw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/RAG-Interview-Prep_-Freshers-to-3-Years-1536x791.pngw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/RAG-Interview-Prep_-Freshers-to-3-Years-595xh.pngw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/RAG-Interview-Prep_-Freshers-to-3-Years.pngw3.webp 1747w" width="768"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-77ebdab e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="77ebdab">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-e8ffa51 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e8ffa51">
<div class="elementor-element elementor-element-22af9d6 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="22af9d6" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-c7b168c elementor-inline-item" itemprop="about">
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-terms">
<span class="elementor-post-info__terms-list">
<a class="elementor-post-info__terms-list-item" href="https://codegnan.com/category/artificial-intelligence/">Artificial Intelligence</a> </span>
</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-5dd1bcf elementor-widget elementor-widget-theme-post-title elementor-page-title elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5dd1bcf" data-widget_type="theme-post-title.default">
<div class="elementor-widget-container" data-bglz="1">
<h3 class="elementor-heading-title elementor-size-default"><a href="https://codegnan.com/blogs/rag-interview-questions/">RAG Interview Questions and Answers: Freshers to 3 Years</a></h3> </div>
</div>
<div class="elementor-element elementor-element-ec26b46 elementor-widget elementor-widget-theme-post-excerpt" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ec26b46" data-widget_type="theme-post-excerpt.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Quick Answer: What Is RAG and Why Is It Important? Retrieval-Augmented Generation (RAG) is an AI architecture that retrieves relevant...				</p></div>
</div>
</div>
<div class="elementor-element elementor-element-bde68d4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bde68d4">
<div class="elementor-element elementor-element-152b113 elementor-widget-divider--view-line elementor-widget elementor-widget-divider" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="152b113" data-widget_type="divider.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-divider" data-bglz="1">
<span class="elementor-divider-separator">
</span>
</div>
</div>
</div>
<div class="elementor-element elementor-element-bb782c4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bb782c4">
<div class="elementor-element elementor-element-88a9130 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="88a9130" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-92a703a elementor-inline-item" itemprop="datePublished">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-calendar"></i> </span>
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-date">
<time>December 16, 2026</time> </span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-7a50761 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7a50761" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://codegnan.com/blogs/rag-interview-questions/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-arrow-right"></i> </span>
<span class="elementor-button-text">Know More</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div aria-roledescription="slide" class="elementor elementor-50287 swiper-slide e-loop-item e-loop-item-55127 post-55127 blogs type-blogs status-publish has-post-thumbnail hentry category-others tag-playwright-automation-testing-interview-questions tag-playwright-coding-interview-questions tag-playwright-interview-questions-for-freshers tag-playwright-typescript-interview-questions" data-bglz="1" data-custom-edit-handle="1" data-elementor-id="50287" data-elementor-post-type="elementor_library" data-elementor-type="loop-item" role="group">
<div class="elementor-element elementor-element-b6ff975 e-con e-atomic-element e-flexbox-base e-default-div e-bd6d4d2" data-bglz="1" data-e-type="e-flexbox" data-element_type="e-flexbox" data-id="b6ff975" data-interaction-id="b6ff975">
<div class="elementor-element elementor-element-e1434ba elementor-widget elementor-widget-theme-post-featured-image elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e1434ba" data-widget_type="theme-post-featured-image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="https://codegnan.com/blogs/playwright-interview-questions/">
<img alt="Playwright Interview Questions Thumbnail" class="attachment-medium_large size-medium_large wp-image-55130" decoding="async" height="395" loading="lazy" sizes="(max-width: 768px) 100vw, 768px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/12/Playwright-Interview-Questions-Thumbnail-768x395.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/12/Playwright-Interview-Questions-Thumbnail-768x395.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/Playwright-Interview-Questions-Thumbnail-300x154.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/Playwright-Interview-Questions-Thumbnail-1024x527.pngw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/Playwright-Interview-Questions-Thumbnail-1536x791.pngw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/Playwright-Interview-Questions-Thumbnail-595xh.pngw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2026/12/Playwright-Interview-Questions-Thumbnail.pngw3.webp 1748w" width="768"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-77ebdab e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="77ebdab">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-e8ffa51 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e8ffa51">
<div class="elementor-element elementor-element-22af9d6 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="22af9d6" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-c7b168c elementor-inline-item" itemprop="about">
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-terms">
<span class="elementor-post-info__terms-list">
<a class="elementor-post-info__terms-list-item" href="https://codegnan.com/category/others/">Others</a> </span>
</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-5dd1bcf elementor-widget elementor-widget-theme-post-title elementor-page-title elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5dd1bcf" data-widget_type="theme-post-title.default">
<div class="elementor-widget-container" data-bglz="1">
<h3 class="elementor-heading-title elementor-size-default"><a href="https://codegnan.com/blogs/playwright-interview-questions/">Playwright Interview Questions for Freshers (2027): Answers with Code</a></h3> </div>
</div>
<div class="elementor-element elementor-element-ec26b46 elementor-widget elementor-widget-theme-post-excerpt" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ec26b46" data-widget_type="theme-post-excerpt.default">
<div class="elementor-widget-container" data-bglz="1">
					Prepare for Playwright interviews with fresher-level questions, short answers, practical TypeScript code examples and a free revision PDF....				</div>
</div>
</div>
<div class="elementor-element elementor-element-bde68d4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bde68d4">
<div class="elementor-element elementor-element-152b113 elementor-widget-divider--view-line elementor-widget elementor-widget-divider" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="152b113" data-widget_type="divider.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-divider" data-bglz="1">
<span class="elementor-divider-separator">
</span>
</div>
</div>
</div>
<div class="elementor-element elementor-element-bb782c4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bb782c4">
<div class="elementor-element elementor-element-88a9130 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="88a9130" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-92a703a elementor-inline-item" itemprop="datePublished">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-calendar"></i> </span>
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-date">
<time>December 14, 2026</time> </span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-7a50761 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7a50761" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://codegnan.com/blogs/playwright-interview-questions/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-arrow-right"></i> </span>
<span class="elementor-button-text">Know More</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div aria-roledescription="slide" class="elementor elementor-50287 swiper-slide e-loop-item e-loop-item-51214 post-51214 blogs type-blogs status-publish has-post-thumbnail hentry category-python tag-codegnan tag-learn-python tag-python-basics tag-python-course tag-python-for-beginners tag-python-interview-questions tag-python-programming tag-python-projects tag-python-syntax tag-python-tutorial" data-bglz="1" data-custom-edit-handle="1" data-elementor-id="50287" data-elementor-post-type="elementor_library" data-elementor-type="loop-item" role="group">
<div class="elementor-element elementor-element-b6ff975 e-con e-atomic-element e-flexbox-base e-default-div e-bd6d4d2" data-bglz="1" data-e-type="e-flexbox" data-element_type="e-flexbox" data-id="b6ff975" data-interaction-id="b6ff975">
<div class="elementor-element elementor-element-e1434ba elementor-widget elementor-widget-theme-post-featured-image elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e1434ba" data-widget_type="theme-post-featured-image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="https://codegnan.com/blogs/how-to-learn-python-from-scratch/">
<img alt="Learn Python from Scratch" class="attachment-medium_large size-medium_large wp-image-55043" decoding="async" height="396" loading="lazy" sizes="(max-width: 768px) 100vw, 768px" src="https://codegnan.com/wp-content/uploads/2026/07/Learn-Python-from-Scratch-恒一-768x396.png" srcset="https://codegnan.com/wp-content/uploads/2026/07/Learn-Python-from-Scratch-恒一-768x396.png 768w, https://codegnan.com/wp-content/uploads/2026/07/Learn-Python-from-Scratch-恒一-300x155.png 300w, https://codegnan.com/wp-content/uploads/2026/07/Learn-Python-from-Scratch-恒一-1024x528.png 1024w, https://codegnan.com/wp-content/uploads/2026/07/Learn-Python-from-Scratch-恒一-1536x791.png 1536w, https://codegnan.com/wp-content/uploads/2026/07/Learn-Python-from-Scratch-恒一-595xh.png 595w, https://codegnan.com/wp-content/uploads/2026/07/Learn-Python-from-Scratch-恒一.png 1747w" width="768"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-77ebdab e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="77ebdab">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-e8ffa51 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e8ffa51">
<div class="elementor-element elementor-element-22af9d6 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="22af9d6" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-c7b168c elementor-inline-item" itemprop="about">
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-terms">
<span class="elementor-post-info__terms-list">
<a class="elementor-post-info__terms-list-item" href="https://codegnan.com/category/python/">Python</a> </span>
</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-5dd1bcf elementor-widget elementor-widget-theme-post-title elementor-page-title elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5dd1bcf" data-widget_type="theme-post-title.default">
<div class="elementor-widget-container" data-bglz="1">
<h3 class="elementor-heading-title elementor-size-default"><a href="https://codegnan.com/blogs/how-to-learn-python-from-scratch/">How to Learn Python from Scratch: A Step-by-Step Beginner’s Guide</a></h3> </div>
</div>
<div class="elementor-element elementor-element-ec26b46 elementor-widget elementor-widget-theme-post-excerpt" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ec26b46" data-widget_type="theme-post-excerpt.default">
<div class="elementor-widget-container" data-bglz="1">
					A complete, step-by-step Python tutorial for absolute beginners. Learn installation, syntax, data types, loops, functions, OOP, file handling, and popular...				</div>
</div>
</div>
<div class="elementor-element elementor-element-bde68d4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bde68d4">
<div class="elementor-element elementor-element-152b113 elementor-widget-divider--view-line elementor-widget elementor-widget-divider" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="152b113" data-widget_type="divider.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-divider" data-bglz="1">
<span class="elementor-divider-separator">
</span>
</div>
</div>
</div>
<div class="elementor-element elementor-element-bb782c4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bb782c4">
<div class="elementor-element elementor-element-88a9130 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="88a9130" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-92a703a elementor-inline-item" itemprop="datePublished">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-calendar"></i> </span>
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-date">
<time>November 30, 2026</time> </span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-7a50761 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7a50761" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://codegnan.com/blogs/how-to-learn-python-from-scratch/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-arrow-right"></i> </span>
<span class="elementor-button-text">Know More</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div aria-roledescription="slide" class="elementor elementor-50287 swiper-slide e-loop-item e-loop-item-52056 post-52056 blogs type-blogs status-publish has-post-thumbnail hentry category-software-testing tag-jobs tag-software-testing-career" data-bglz="1" data-custom-edit-handle="1" data-elementor-id="50287" data-elementor-post-type="elementor_library" data-elementor-type="loop-item" role="group">
<div class="elementor-element elementor-element-b6ff975 e-con e-atomic-element e-flexbox-base e-default-div e-bd6d4d2" data-bglz="1" data-e-type="e-flexbox" data-element_type="e-flexbox" data-id="b6ff975" data-interaction-id="b6ff975">
<div class="elementor-element elementor-element-e1434ba elementor-widget elementor-widget-theme-post-featured-image elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e1434ba" data-widget_type="theme-post-featured-image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="https://codegnan.com/blogs/how-to-start-a-career-in-software-testing/">
<img alt="Start Your Software Testing Career" class="attachment-medium_large size-medium_large wp-image-55045" decoding="async" height="396" loading="lazy" sizes="(max-width: 768px) 100vw, 768px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/08/Start-Your-Software-Testing-Career-768x396.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/08/Start-Your-Software-Testing-Career-768x396.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/08/Start-Your-Software-Testing-Career-300x155.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/08/Start-Your-Software-Testing-Career-1024x528.pngw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2026/08/Start-Your-Software-Testing-Career-1536x791.pngw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2026/08/Start-Your-Software-Testing-Career-595xh.pngw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2026/08/Start-Your-Software-Testing-Career.pngw3.webp 1747w" width="768"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-77ebdab e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="77ebdab">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-e8ffa51 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e8ffa51">
<div class="elementor-element elementor-element-22af9d6 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="22af9d6" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-c7b168c elementor-inline-item" itemprop="about">
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-terms">
<span class="elementor-post-info__terms-list">
<a class="elementor-post-info__terms-list-item" href="https://codegnan.com/category/software-testing/">Software Testing</a> </span>
</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-5dd1bcf elementor-widget elementor-widget-theme-post-title elementor-page-title elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5dd1bcf" data-widget_type="theme-post-title.default">
<div class="elementor-widget-container" data-bglz="1">
<h3 class="elementor-heading-title elementor-size-default"><a href="https://codegnan.com/blogs/how-to-start-a-career-in-software-testing/">How to Start a Career in Software Testing (2026 Guide)</a></h3> </div>
</div>
<div class="elementor-element elementor-element-ec26b46 elementor-widget elementor-widget-theme-post-excerpt" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ec26b46" data-widget_type="theme-post-excerpt.default">
<div class="elementor-widget-container" data-bglz="1">
					Learn how to start a career in software testing in 2026. Explore skills, tools, certifications, salary, and a step-by-step roadmap...				</div>
</div>
</div>
<div class="elementor-element elementor-element-bde68d4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bde68d4">
<div class="elementor-element elementor-element-152b113 elementor-widget-divider--view-line elementor-widget elementor-widget-divider" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="152b113" data-widget_type="divider.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-divider" data-bglz="1">
<span class="elementor-divider-separator">
</span>
</div>
</div>
</div>
<div class="elementor-element elementor-element-bb782c4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bb782c4">
<div class="elementor-element elementor-element-88a9130 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="88a9130" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-92a703a elementor-inline-item" itemprop="datePublished">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-calendar"></i> </span>
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-date">
<time>November 29, 2026</time> </span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-7a50761 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7a50761" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://codegnan.com/blogs/how-to-start-a-career-in-software-testing/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-arrow-right"></i> </span>
<span class="elementor-button-text">Know More</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div aria-roledescription="slide" class="elementor elementor-50287 swiper-slide e-loop-item e-loop-item-50440 post-50440 blogs type-blogs status-publish has-post-thumbnail hentry category-python tag-backend-development tag-career-in-python tag-coding-bootcamp tag-css tag-django tag-flask tag-frontend-development tag-full-stack-developer tag-full-stack-development-2026 tag-full-stack-projects tag-git tag-github tag-html tag-javascript tag-learn-coding tag-learn-python-full-stack tag-postgresql tag-programming-career tag-python-developer-jobs tag-python-developer-roadmap tag-python-for-beginners tag-python-full-stack tag-python-full-stack-course tag-python-full-stack-development tag-python-full-stack-roadmap tag-python-projects tag-rest-api tag-software-development tag-sql tag-tech-career tag-web-development" data-bglz="1" data-custom-edit-handle="1" data-elementor-id="50287" data-elementor-post-type="elementor_library" data-elementor-type="loop-item" role="group">
<div class="elementor-element elementor-element-b6ff975 e-con e-atomic-element e-flexbox-base e-default-div e-bd6d4d2" data-bglz="1" data-e-type="e-flexbox" data-element_type="e-flexbox" data-id="b6ff975" data-interaction-id="b6ff975">
<div class="elementor-element elementor-element-e1434ba elementor-widget elementor-widget-theme-post-featured-image elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e1434ba" data-widget_type="theme-post-featured-image.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="https://codegnan.com/blogs/can-a-beginner-learn-python-full-stack-in-6-months/">
<img alt="Python Full Stack in 6 Months" class="attachment-medium_large size-medium_large wp-image-55018" decoding="async" height="396" loading="lazy" sizes="(max-width: 768px) 100vw, 768px" src="https://codegnan.com/wp-content/w3-webp/uploads/2026/07/Python-Full-Stack-in-6-Months-768x396.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2026/07/Python-Full-Stack-in-6-Months-768x396.pngw3.webp 768w, https://codegnan.com/wp-content/w3-webp/uploads/2026/07/Python-Full-Stack-in-6-Months-300x155.pngw3.webp 300w, https://codegnan.com/wp-content/w3-webp/uploads/2026/07/Python-Full-Stack-in-6-Months-1024x528.pngw3.webp 1024w, https://codegnan.com/wp-content/w3-webp/uploads/2026/07/Python-Full-Stack-in-6-Months-1536x791.pngw3.webp 1536w, https://codegnan.com/wp-content/w3-webp/uploads/2026/07/Python-Full-Stack-in-6-Months-595xh.pngw3.webp 595w, https://codegnan.com/wp-content/w3-webp/uploads/2026/07/Python-Full-Stack-in-6-Months.pngw3.webp 1747w" width="768"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-77ebdab e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="77ebdab">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-e8ffa51 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e8ffa51">
<div class="elementor-element elementor-element-22af9d6 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="22af9d6" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-c7b168c elementor-inline-item" itemprop="about">
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-terms">
<span class="elementor-post-info__terms-list">
<a class="elementor-post-info__terms-list-item" href="https://codegnan.com/category/python/">Python</a> </span>
</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-5dd1bcf elementor-widget elementor-widget-theme-post-title elementor-page-title elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5dd1bcf" data-widget_type="theme-post-title.default">
<div class="elementor-widget-container" data-bglz="1">
<h3 class="elementor-heading-title elementor-size-default"><a href="https://codegnan.com/blogs/can-a-beginner-learn-python-full-stack-in-6-months/">Can a Beginner Learn Python Full Stack in 6 Months?</a></h3> </div>
</div>
<div class="elementor-element elementor-element-ec26b46 elementor-widget elementor-widget-theme-post-excerpt" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ec26b46" data-widget_type="theme-post-excerpt.default">
<div class="elementor-widget-container" data-bglz="1">
					Wondering if six months is enough to learn Python full stack development? This guide covers a realistic month-by-month roadmap, essential...				</div>
</div>
</div>
<div class="elementor-element elementor-element-bde68d4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bde68d4">
<div class="elementor-element elementor-element-152b113 elementor-widget-divider--view-line elementor-widget elementor-widget-divider" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="152b113" data-widget_type="divider.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-divider" data-bglz="1">
<span class="elementor-divider-separator">
</span>
</div>
</div>
</div>
<div class="elementor-element elementor-element-bb782c4 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="bb782c4">
<div class="elementor-element elementor-element-88a9130 elementor-widget elementor-widget-post-info" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="88a9130" data-widget_type="post-info.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-inline-items elementor-icon-list-items elementor-post-info">
<li class="elementor-icon-list-item elementor-repeater-item-92a703a elementor-inline-item" itemprop="datePublished">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-calendar"></i> </span>
<span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-date">
<time>November 26, 2026</time> </span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-7a50761 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7a50761" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://codegnan.com/blogs/can-a-beginner-learn-python-full-stack-in-6-months/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-arrow-right"></i> </span>
<span class="elementor-button-text">Know More</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-ef1300e elementor-align-center elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ef1300e" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="https://codegnan.com/blogs/">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<i aria-hidden="true" class="fas fa-arrow-right"></i> </span>
<span class="elementor-button-text">View All Blogs</span>
</span>
</a>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-b44e52e e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b44e52e">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-d808932 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d808932" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">FAQs</h2> </div>
</div>
<div class="elementor-element elementor-element-2b84b4e elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2b84b4e" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Frequently Asked Questions</h2> </div>
</div>
<div class="elementor-element elementor-element-d856480 elementor-widget elementor-widget-n-accordion" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d856480" data-settings='{"default_state":"expanded","max_items_expended":"one","n_accordion_animation_duration":{"unit":"ms","size":400,"sizes":[]}}' data-widget_type="nested-accordion.default">
<div class="elementor-widget-container" data-bglz="1">
<div aria-label="Accordion. Open links with Enter or Space, close with Escape, and navigate with Arrow Keys" class="e-n-accordion" data-bglz="1">
<details class="e-n-accordion-item" id="e-n-accordion-item-2260" open="">
<summary aria-controls="e-n-accordion-item-2260" aria-expanded="true" class="e-n-accordion-item-title" data-accordion-index="1" tabindex="0">
<span class="e-n-accordion-item-title-header"><div class="e-n-accordion-item-title-text" data-bglz="1"> 1. What courses does Codegnan offer? </div></span>
<span class="e-n-accordion-item-title-icon">
<span class="e-opened"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7d3a67841bc2184c78c0e37aed11913.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
<span class="e-closed"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7627bf032c4e42f04180aa576938d3d1.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
</span>
</summary>
<div aria-labelledby="e-n-accordion-item-2260" class="elementor-element elementor-element-1cc079b e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="1cc079b" role="region">
<div class="elementor-element elementor-element-d1ec617 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d1ec617" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>We offer job-oriented programs in Python Full Stack, Java Full Stack, MERN Stack, Data Science, Data Analytics, AWS, Software Testing, Applied Agentic AI and C Programming.</p> </div>
</div>
</div>
</details>
<details class="e-n-accordion-item" id="e-n-accordion-item-2261">
<summary aria-controls="e-n-accordion-item-2261" aria-expanded="false" class="e-n-accordion-item-title" data-accordion-index="2" tabindex="-1">
<span class="e-n-accordion-item-title-header"><div class="e-n-accordion-item-title-text" data-bglz="1"> 2. Who can join these courses? </div></span>
<span class="e-n-accordion-item-title-icon">
<span class="e-opened"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7d3a67841bc2184c78c0e37aed11913.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
<span class="e-closed"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7627bf032c4e42f04180aa576938d3d1.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
</span>
</summary>
<div aria-labelledby="e-n-accordion-item-2261" class="elementor-element elementor-element-e5f0e84 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e5f0e84" role="region">
<div class="elementor-element elementor-element-e47ee31 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="e47ee31" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Our programs are ideal for pursuing students, fresh graduates, job seekers, and anyone who wants to switch to an IT career.</p> </div>
</div>
</div>
</details>
<details class="e-n-accordion-item" id="e-n-accordion-item-2262">
<summary aria-controls="e-n-accordion-item-2262" aria-expanded="false" class="e-n-accordion-item-title" data-accordion-index="3" tabindex="-1">
<span class="e-n-accordion-item-title-header"><div class="e-n-accordion-item-title-text" data-bglz="1"> 3. Do I need any prior programming knowledge? </div></span>
<span class="e-n-accordion-item-title-icon">
<span class="e-opened"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7d3a67841bc2184c78c0e37aed11913.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
<span class="e-closed"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7627bf032c4e42f04180aa576938d3d1.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
</span>
</summary>
<div aria-labelledby="e-n-accordion-item-2262" class="elementor-element elementor-element-ad7504a e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ad7504a" role="region">
<div class="elementor-element elementor-element-52b8bfe elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="52b8bfe" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>No, All our courses start from fundamentals and gradually move to advanced concepts.</p> </div>
</div>
</div>
</details>
<details class="e-n-accordion-item" id="e-n-accordion-item-2263">
<summary aria-controls="e-n-accordion-item-2263" aria-expanded="false" class="e-n-accordion-item-title" data-accordion-index="4" tabindex="-1">
<span class="e-n-accordion-item-title-header"><div class="e-n-accordion-item-title-text" data-bglz="1"> 4. What learning modes do you offer? </div></span>
<span class="e-n-accordion-item-title-icon">
<span class="e-opened"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7d3a67841bc2184c78c0e37aed11913.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
<span class="e-closed"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7627bf032c4e42f04180aa576938d3d1.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
</span>
</summary>
<div aria-labelledby="e-n-accordion-item-2263" class="elementor-element elementor-element-e9068e0 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e9068e0" role="region">
<div class="elementor-element elementor-element-7c63e8d elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7c63e8d" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>We provide offline, online, and hybrid training across our branches in Hyderabad, Vijayawada, and Visakhapatnam.</p> </div>
</div>
</div>
</details>
<details class="e-n-accordion-item" id="e-n-accordion-item-2264">
<summary aria-controls="e-n-accordion-item-2264" aria-expanded="false" class="e-n-accordion-item-title" data-accordion-index="5" tabindex="-1">
<span class="e-n-accordion-item-title-header"><div class="e-n-accordion-item-title-text" data-bglz="1"> 5. Do you provide placements? </div></span>
<span class="e-n-accordion-item-title-icon">
<span class="e-opened"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7d3a67841bc2184c78c0e37aed11913.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
<span class="e-closed"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7627bf032c4e42f04180aa576938d3d1.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
</span>
</summary>
<div aria-labelledby="e-n-accordion-item-2264" class="elementor-element elementor-element-afb3139 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="afb3139" role="region">
<div class="elementor-element elementor-element-702032a elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="702032a" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>We offer 100% placement assistance including resume building, mock interviews, interview prep and job alerts.</p> </div>
</div>
</div>
</details>
<details class="e-n-accordion-item" id="e-n-accordion-item-2265">
<summary aria-controls="e-n-accordion-item-2265" aria-expanded="false" class="e-n-accordion-item-title" data-accordion-index="6" tabindex="-1">
<span class="e-n-accordion-item-title-header"><div class="e-n-accordion-item-title-text" data-bglz="1"> 6. How many students have been placed so far? </div></span>
<span class="e-n-accordion-item-title-icon">
<span class="e-opened"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7d3a67841bc2184c78c0e37aed11913.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
<span class="e-closed"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7627bf032c4e42f04180aa576938d3d1.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
</span>
</summary>
<div aria-labelledby="e-n-accordion-item-2265" class="elementor-element elementor-element-0c2fe04 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="0c2fe04" role="region">
<div class="elementor-element elementor-element-6625554 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6625554" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Since 2018, Codegnan has successfully placed 0 + students in IT companies across India.</p> </div>
</div>
</div>
</details>
<details class="e-n-accordion-item" id="e-n-accordion-item-2266">
<summary aria-controls="e-n-accordion-item-2266" aria-expanded="false" class="e-n-accordion-item-title" data-accordion-index="7" tabindex="-1">
<span class="e-n-accordion-item-title-header"><div class="e-n-accordion-item-title-text" data-bglz="1"> 7. What types of companies hire Codegnan students? </div></span>
<span class="e-n-accordion-item-title-icon">
<span class="e-opened"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7d3a67841bc2184c78c0e37aed11913.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
<span class="e-closed"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7627bf032c4e42f04180aa576938d3d1.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
</span>
</summary>
<div aria-labelledby="e-n-accordion-item-2266" class="elementor-element elementor-element-569d525 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="569d525" role="region">
<div class="elementor-element elementor-element-447eaf3 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="447eaf3" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Our students get placed in MNCs, product based companies, startups, and IT consultancies across Hyderabad, Bangalore, Pune, Chennai, and more.</p> </div>
</div>
</div>
</details>
<details class="e-n-accordion-item" id="e-n-accordion-item-2267">
<summary aria-controls="e-n-accordion-item-2267" aria-expanded="false" class="e-n-accordion-item-title" data-accordion-index="8" tabindex="-1">
<span class="e-n-accordion-item-title-header"><div class="e-n-accordion-item-title-text" data-bglz="1"> 8. What salary packages can I expect as a fresher? </div></span>
<span class="e-n-accordion-item-title-icon">
<span class="e-opened"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/e7d3a67841bc2184c78c0e37aed11913.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
<span class="e-closed"><img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/7627bf032c4e42f04180aa576938d3d1.svg" height="22" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='22'%20height='22'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="22"/></span>
</span>
</summary>
<div aria-labelledby="e-n-accordion-item-2267" class="elementor-element elementor-element-e266ec0 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e266ec0" role="region">
<div class="elementor-element elementor-element-84db3c7 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="84db3c7" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Freshers typically receive packages ranging from 2.5 LPA to 7 LPA, depending on skill, performance, and company.</p> </div>
</div>
</div>
</details>
</div>
<script type="application/ld+json">{"@context":"https:\/\/schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":"1. What courses does Codegnan offer?","acceptedAnswer":{"@type":"Answer","text":"We offer job-oriented programs in Python Full Stack, Java Full Stack, MERN Stack, Data Science, Data Analytics, AWS, Software Testing, Applied Agentic AI and C Programming."}},{"@type":"Question","name":"2. Who can join these courses?","acceptedAnswer":{"@type":"Answer","text":"Our programs are ideal for pursuing students, fresh graduates, job seekers, and anyone who wants to switch to an IT career."}},{"@type":"Question","name":"3. Do I need any prior programming knowledge?","acceptedAnswer":{"@type":"Answer","text":"No, All our courses start from fundamentals and gradually move to advanced concepts."}},{"@type":"Question","name":"4. What learning modes do you offer?","acceptedAnswer":{"@type":"Answer","text":"We provide offline, online, and hybrid training across our branches in Hyderabad, Vijayawada, and Visakhapatnam."}},{"@type":"Question","name":"5. Do you provide placements?","acceptedAnswer":{"@type":"Answer","text":"We offer 100% placement assistance including resume building, mock interviews, interview prep and job alerts."}},{"@type":"Question","name":"6. How many students have been placed so far?","acceptedAnswer":{"@type":"Answer","text":"Since 2018, Codegnan has successfully placed 0 + students in IT companies across India."}},{"@type":"Question","name":"7. What types of companies hire Codegnan students?","acceptedAnswer":{"@type":"Answer","text":"Our students get placed in MNCs, product based companies, startups, and IT consultancies across Hyderabad, Bangalore, Pune, Chennai, and more."}},{"@type":"Question","name":"8. What salary packages can I expect as a fresher?","acceptedAnswer":{"@type":"Answer","text":"Freshers typically receive packages ranging from 2.5 LPA to 7 LPA, depending on skill, performance, and company."}}]}</script>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-3cb5c86 e-con-full e-flex e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3cb5c86">
<div class="elementor-element elementor-element-d4da4a1 elementor-widget elementor-widget-shortcode" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d4da4a1" data-widget_type="shortcode.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-shortcode" data-bglz="1"> <div class="elementor elementor-28236" data-bglz="1" data-elementor-id="28236" data-elementor-post-type="elementor_library" data-elementor-type="container">
<div class="elementor-element elementor-element-18381f4e e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="18381f4e" data-settings='{"background_background":"gradient"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-47c2cede e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="47c2cede" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-51abcd02 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="51abcd02">
<div class="elementor-element elementor-element-608557eb elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="608557eb" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Avatar-group" class="attachment-medium_large size-medium_large wp-image-23709" decoding="async" height="118" loading="lazy" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Avatar-group.pngw3.webp" width="246"/> </div>
</div>
<div class="elementor-element elementor-element-56b1790a elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="56b1790a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Still have questions?</h2> </div>
</div>
<div class="elementor-element elementor-element-36426e66 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="36426e66" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<p class="elementor-heading-title elementor-size-default">Can’t find the answer you’re looking for? Please contact to our friendly team.</p> </div>
</div>
<div class="elementor-element elementor-element-70df70cd elementor-align-center elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="70df70cd" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjI1MzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</a>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-42947627 e-con-full elementor-hidden-mobile elementor-hidden-tablet e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="42947627">
<div class="elementor-element elementor-element-368db62b elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="368db62b" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Career Upgrade thumbnail - Codegnan" class="attachment-large size-large wp-image-23710" decoding="async" height="496" loading="lazy" sizes="(max-width: 407px) 100vw, 407px" src="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Red-and-Black-Simple-YouTube-Thumbnail-13-2-1.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Red-and-Black-Simple-YouTube-Thumbnail-13-2-1.pngw3.webp 407w, https://codegnan.com/wp-content/w3-webp/uploads/2025/11/Red-and-Black-Simple-YouTube-Thumbnail-13-2-1-246x300.pngw3.webp 246w" width="407"/> </div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</main>
<footer class="elementor elementor-23434 elementor-location-footer" data-elementor-id="23434" data-elementor-post-type="elementor_library" data-elementor-type="footer">
<div class="elementor-element elementor-element-09fe858 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="09fe858" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-931ec09 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="931ec09">
<div class="elementor-element elementor-element-1aac38f elementor-button-align-stretch elementor-widget elementor-widget-form" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1aac38f" data-settings='{"button_width":"40","step_next_label":"Next","step_previous_label":"Previous","button_width_mobile":"100","step_type":"number_text","step_icon_shape":"circle"}' data-widget_type="form.default">
<div class="elementor-widget-container" data-bglz="1">
<form aria-label="Footer Subscribe" class="elementor-form" method="post" name="Footer Subscribe">
<input name="post_id" type="hidden" value="23434"/>
<input name="form_id" type="hidden" value="1aac38f"/>
<input name="referer_title" type="hidden" value="Software Testing Course in Vijayawada With 100% Placement"/>
<input name="queried_id" type="hidden" value="15576"/>
<div class="elementor-form-fields-wrapper elementor-labels-above" data-bglz="1">
<div class="elementor-field-type-email elementor-field-group elementor-column elementor-field-group-email elementor-col-60 elementor-sm-100 elementor-field-required" data-bglz="1">
<input class="elementor-field elementor-size-sm elementor-field-textual" id="form-field-email" name="form_fields[email]" placeholder="Enter your email" required="required" size="1" type="email"/>
</div>
<div class="elementor-field-group elementor-column elementor-field-type-submit elementor-col-40 e-form__buttons elementor-sm-100" data-bglz="1">
<button class="elementor-button elementor-size-sm" type="submit">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Join Community</span>
</span>
</button>
</div>
</div>
</form>
</div>
</div>
</div>
<div class="elementor-element elementor-element-f53bf2d e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f53bf2d">
<div class="elementor-element elementor-element-bddca6a elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bddca6a" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Get Free</h2> </div>
</div>
<div class="elementor-element elementor-element-8d98e9f elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8d98e9f" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h3 class="elementor-heading-title elementor-size-default">Hackathon- Events- Communities - Workshops</h3> </div>
</div>
<div class="elementor-element elementor-element-d9b69dd elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d9b69dd" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<p class="elementor-heading-title elementor-size-default">Join Our Learning Community &amp; Explore Free Resources</p> </div>
</div>
<div class="elementor-element elementor-element-3f303f7 e-con-full e-grid e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3f303f7">
<div class="elementor-element elementor-element-1d4459e elementor-icon-list--layout-inline elementor-mobile-align-center elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1d4459e" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<a href="/hackathon/">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/d1610aefce7b49f69500eabbbe3b07a7.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </span>
<span class="elementor-icon-list-text">Hackathon</span>
</a>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-276a4a5 elementor-icon-list--layout-inline elementor-mobile-align-center elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="276a4a5" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<a href="/upcoming-events/">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/55f6bb409dd8042f8e0703b52889a71c.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </span>
<span class="elementor-icon-list-text">Events</span>
</a>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-bc9317d elementor-icon-list--layout-inline elementor-mobile-align-center elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bc9317d" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<a href="/workshops/">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/d164580810d385ab4982fe9792c1ab8e.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </span>
<span class="elementor-icon-list-text">Workshops</span>
</a>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-3098150 elementor-icon-list--layout-inline elementor-mobile-align-center elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3098150" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items elementor-inline-items">
<li class="elementor-icon-list-item elementor-inline-item">
<a href="/our-community/">
<span class="elementor-icon-list-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/58de5cd4f32d348317975bf9a8184f6c.svg" height="30" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='30'%20height='30'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="30"/> </span>
<span class="elementor-icon-list-text">Communities</span>
</a>
</li>
</ul>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-8ca7996 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="8ca7996" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-595acfe e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="595acfe">
<div class="elementor-element elementor-element-317a553 elementor-widget elementor-widget-theme-site-logo elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="317a553" data-widget_type="theme-site-logo.default">
<div class="elementor-widget-container" data-bglz="1">
<a href="https://codegnan.com">
<img alt="Codegnan logo" class="attachment-full size-full wp-image-24909" fetchpriority="high" height="102" loading="eager" sizes="(max-width: 420px) 100vw, 420px" src="https://codegnan.com/wp-content/w3-webp/uploads/2023/05/Codegnan-New-Logo.pngw3.webp" srcset="https://codegnan.com/wp-content/w3-webp/uploads/2023/05/Codegnan-New-Logo.pngw3.webp 420w, https://codegnan.com/wp-content/w3-webp/uploads/2023/05/Codegnan-New-Logo-300x73.pngw3.webp 300w" width="420"/> </a>
</div>
</div>
<div class="elementor-element elementor-element-873156b elementor-widget-tablet__width-initial elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="873156b" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Since 2018, we are bringing international teaching standards to the tech aspirants globally. Nurture your inner coder with us and take charge of your coding career with the top trending and high-paying technologies. This is the right time to enlighten your code “GNAN”.</p> </div>
</div>
</div>
<div class="elementor-element elementor-element-c35baa2 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="c35baa2">
<div class="elementor-element elementor-element-5f5437d e-con-full elementor-hidden-tablet e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="5f5437d">
</div>
<div class="elementor-element elementor-element-ff53155 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="ff53155">
<div class="elementor-element elementor-element-a1ec392 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a1ec392" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<p class="elementor-heading-title elementor-size-default">Company</p> </div>
</div>
<div class="elementor-element elementor-element-1357589 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1357589" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<a href="/blogs/">
<span class="elementor-icon-list-text">Blogs</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/about-us/">
<span class="elementor-icon-list-text">About Us</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/internships/">
<span class="elementor-icon-list-text">Internships</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="https://placements.codegnan.com/">
<span class="elementor-icon-list-text">Placements</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/job-accelerator-program/">
<span class="elementor-icon-list-text">Job Acceleration Program</span>
</a>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-1dc9ccd e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="1dc9ccd">
<div class="elementor-element elementor-element-43100f5 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="43100f5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<p class="elementor-heading-title elementor-size-default">Our Courses</p> </div>
</div>
<div class="elementor-element elementor-element-f0f8275 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f0f8275" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<a href="/full-stack-java-training-course-in-vijayawada/">
<span class="elementor-icon-list-text">Java Full Stack</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/python-full-stack-training-course-in-vijayawada/">
<span class="elementor-icon-list-text">Python Full Stack</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/data-analytics-course-in-vijayawada/">
<span class="elementor-icon-list-text">Data Analytics</span>
</a>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-1696319 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="1696319">
<div class="elementor-element elementor-element-c15fb28 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c15fb28" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<a href="/data-structures-and-algorithms-training-in-vijayawada/">
<span class="elementor-icon-list-text">Data Structures</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/c-programming-course-training-in-vijayawada/">
<span class="elementor-icon-list-text">C Programming</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/software-testing-training-course-in-vijayawada/">
<span class="elementor-icon-list-text">Software Testing</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/data-science-course-training-in-vijayawada/">
<span class="elementor-icon-list-text">Data Science</span>
</a>
</li>
</ul>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-f65abe2 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="f65abe2" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-65cd030 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="65cd030" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-49bc504 elementor-position-inline-end elementor-mobile-position-inline-start elementor-view-default elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="49bc504" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<a aria-label="Vijayawada" class="elementor-icon" href="/vijayawada-campus/" tabindex="-1">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/d8790cc145688cb83854939cedd6d3cf.svg" height="48" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='48'%20height='48'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="48"/> </a>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<a href="/vijayawada-campus/">
							Vijayawada						</a>
</h3>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-18a4978 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="18a4978" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
									40-5-19/16, Prasad Naidu Complex, P.B.Siddhartha Bus stop, Moghalrajpuram, Vijayawada, Andhra Pradesh, 520010.								</div>
</div>
<div class="elementor-element elementor-element-f55fc2f elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f55fc2f" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="tel:+91-6301341478">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">6301341478</span>
</span>
</a>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-8b903bb e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="8b903bb" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-06a38f2 elementor-position-inline-end elementor-mobile-position-inline-start elementor-view-default elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="06a38f2" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<a aria-label="Hyderabad: JNTUH" class="elementor-icon" href="/hyderabad/" tabindex="-1">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/d8790cc145688cb83854939cedd6d3cf.svg" height="48" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='48'%20height='48'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="48"/> </a>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<a href="/hyderabad/">
							Hyderabad: JNTUH						</a>
</h3>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-70d719f elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="70d719f" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
									Kothwal Madhava Reddy Plaza, Beside Indian Oil Petrol Bunk, JNTUH Metro Station, Nizampet X Roads, Hyderabad, 500072.								</div>
</div>
<div class="elementor-element elementor-element-dcbe4d7 elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="dcbe4d7" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="tel:+91-8977544092">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">8977544092</span>
</span>
</a>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-b161ade e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="b161ade" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-31152bb elementor-position-inline-end elementor-mobile-position-inline-start elementor-view-default elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="31152bb" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<a aria-label="Visakhapatnam" class="elementor-icon" href="/visakhapatnam-campus/" tabindex="-1">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/d8790cc145688cb83854939cedd6d3cf.svg" height="48" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='48'%20height='48'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="48"/> </a>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<a href="/visakhapatnam-campus/">
							Visakhapatnam						</a>
</h3>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-4e61359 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4e61359" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
									1st floor, ASN City Center, 1st Ln, opposite Bank of India, Dwaraka Nagar, Visakhapatnam, Andhra Pradesh 530016								</div>
</div>
<div class="elementor-element elementor-element-db00e5a elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="db00e5a" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="tel:+91-9966992587">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">9966992587</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-d03ad5c e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="d03ad5c" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-5f4bda3 elementor-align-center elementor-widget elementor-widget-button" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5f4bda3" data-widget_type="button.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-button-wrapper" data-bglz="1">
<a class="elementor-button elementor-button-link elementor-size-sm" href="#elementor-action%3Aaction%3Dpopup%3Aopen%26settings%3DeyJpZCI6IjM5NzMyIiwidG9nZ2xlIjpmYWxzZX0%3D">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Our Branches</span>
</span>
</a>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-87b1c4a e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="87b1c4a" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-9c77a00 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="9c77a00" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-d755f59 elementor-position-inline-end elementor-mobile-position-inline-start elementor-view-default elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="d755f59" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/720059a9866a4c06920de8f77ca1b1b6.svg" height="48" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='48'%20height='48'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="48"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Our Courses in Vijayawada						</span>
</h3>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-94232e7 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="94232e7" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<a href="/python-training-in-vijayawada/">
<span class="elementor-icon-list-text">Python Training in Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/python-full-stack-training-course-in-vijayawada/">
<span class="elementor-icon-list-text">Python Full Stack Course Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/full-stack-java-training-course-in-vijayawada/">
<span class="elementor-icon-list-text">Full Stack Java Course in Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/data-science-course-training-in-vijayawada/">
<span class="elementor-icon-list-text">Data Science Training in Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/machine-learning-training-in-vijayawada/">
<span class="elementor-icon-list-text">Machine Learning in Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/react-js-training-course-in-vijayawada/">
<span class="elementor-icon-list-text">React JS Training in Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/data-structures-and-algorithms-training-in-vijayawada/">
<span class="elementor-icon-list-text">Data Structures Course in Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/c-programming-course-training-in-vijayawada/">
<span class="elementor-icon-list-text">C Programming Course in Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/software-testing-training-course-in-vijayawada/">
<span class="elementor-icon-list-text">Software Testing Training Course in Vijayawada</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/full-stack-developer-course-in-vijayawada/">
<span class="elementor-icon-list-text">Full Stack Developer Course in Vijayawada</span>
</a>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-cfb1f8b e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="cfb1f8b" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-f14f408 elementor-position-inline-end elementor-mobile-position-inline-start elementor-view-default elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f14f408" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/720059a9866a4c06920de8f77ca1b1b6.svg" height="48" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='48'%20height='48'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="48"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Our Courses in  Hyderabad						</span>
</h3>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-c5625df elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="c5625df" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<a href="/python-training-course-in-hyderabad/">
<span class="elementor-icon-list-text">Python Training in Hyderabad</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/python-full-stack-developer-course-in-hyderabad/">
<span class="elementor-icon-list-text">Python Full Stack Training in Hyderabad</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/core-java-training-course-in-hyderabad/">
<span class="elementor-icon-list-text">Core Java Training in Hyderabad</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/full-stack-java-training-course-in-hyderabad/">
<span class="elementor-icon-list-text">Java Full Stack Course in Hyderabad</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/data-science-course-training-in-hyderabad/">
<span class="elementor-icon-list-text">Data Science Training in Hyderabad</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/machine-learning-course-training-in-hyderabad/">
<span class="elementor-icon-list-text">Machine Learning Course in Hyderabad</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/software-testing-training-course-in-hyderabad/">
<span class="elementor-icon-list-text">Software Testing Training in Hyderabad</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/full-stack-developer-course-in-hyderabad/">
<span class="elementor-icon-list-text">Full Stack Developer Course in Hyderabad</span>
</a>
</li>
</ul>
</div>
</div>
</div>
<div class="elementor-element elementor-element-70995dd e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="70995dd" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-69c380b elementor-position-inline-end elementor-mobile-position-inline-start elementor-view-default elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="69c380b" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-icon" data-bglz="1">
<span class="elementor-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/720059a9866a4c06920de8f77ca1b1b6.svg" height="48" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='48'%20height='48'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="48"/> </span>
</div>
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							Our Courses in Visakhapatnam						</span>
</h3>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-9ca2ed0 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9ca2ed0" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<a href="/python-course-in-visakhapatnam/">
<span class="elementor-icon-list-text">Python Course in Visakhapatnam</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/python-full-stack-course-in-visakhapatnam/">
<span class="elementor-icon-list-text">Python Full Stack Developer Course in Visakhapatnam</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/java-course-in-visakhapatnam/">
<span class="elementor-icon-list-text">Core Java Training in Visakhapatnam</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/software-testing-training-in-visakhapatnam/">
<span class="elementor-icon-list-text">Software Testing Training Course in Visakhapatnam</span>
</a>
</li>
<li class="elementor-icon-list-item">
<a href="/full-stack-developer-course-in-visakhapatnam/">
<span class="elementor-icon-list-text">Full Stack Developer Course in Visakhapatnam</span>
</a>
</li>
</ul>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-a43f875 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="a43f875" data-settings='{"background_background":"classic"}'>
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-1bb4eb2 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="1bb4eb2">
<div class="elementor-element elementor-element-2d8d069 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2d8d069" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>© 2026 Codegnan. All rights reserved.</p> </div>
</div>
</div>
<div class="elementor-element elementor-element-2bc1b12 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2bc1b12">
<div class="elementor-element elementor-element-9acddf6 e-grid-align-right e-grid-align-mobile-left elementor-shape-rounded elementor-grid-0 elementor-widget elementor-widget-social-icons" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9acddf6" data-widget_type="social-icons.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-social-icons-wrapper elementor-grid" data-bglz="1" role="list">
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-linkedin elementor-repeater-item-507f25e" href="https://www.linkedin.com/company/codegnan" target="_blank">
<span class="elementor-screen-only">Linkedin</span>
<i aria-hidden="true" class="fab fa-linkedin"></i> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-youtube elementor-repeater-item-e9e1764" href="https://www.youtube.com/@Codegnan" target="_blank">
<span class="elementor-screen-only">Youtube</span>
<i aria-hidden="true" class="fab fa-youtube"></i> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-facebook elementor-repeater-item-e9c990a" href="https://www.facebook.com/codegnan/" target="_blank">
<span class="elementor-screen-only">Facebook</span>
<i aria-hidden="true" class="fab fa-facebook"></i> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-x-twitter elementor-repeater-item-4586383" href="https://twitter.com/codegnandotcom" target="_blank">
<span class="elementor-screen-only">X-twitter</span>
<i aria-hidden="true" class="fab fa-x-twitter"></i> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-instagram elementor-repeater-item-92d33a3" href="https://www.instagram.com/codegnan/?hl=en" target="_blank">
<span class="elementor-screen-only">Instagram</span>
<i aria-hidden="true" class="fab fa-instagram"></i> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-whatsapp elementor-repeater-item-d3d89a0" href="https://wa.me/919966188862?text=I'm%20inquiring%20about%20the%20100%%20Placement%20Assistance%20Courses%20for%20freshers" target="_blank">
<span class="elementor-screen-only">Whatsapp</span>
<i aria-hidden="true" class="fab fa-whatsapp"></i> </a>
</span>
<span class="elementor-grid-item" role="listitem">
<a class="elementor-icon elementor-social-icon elementor-social-icon-telegram elementor-repeater-item-bcf0a46" href="https://t.me/codegnan" target="_blank">
<span class="elementor-screen-only">Telegram</span>
<i aria-hidden="true" class="fab fa-telegram"></i> </a>
</span>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-3ba25f7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="3ba25f7">
</div>
</div>
</div>
</footer>
<script type="speculationrules">
{"prefetch":[{"source":"document","where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":["/wp-*.php","/wp-admin/*","/wp-content/uploads/*","/wp-content/*","/wp-content/plugins/*","/wp-content/themes/hello-theme-child-master/*","/wp-content/themes/hello-elementor/*","/*\\?(.+)"]}},{"not":{"selector_matches":"a[rel~=\"nofollow\"]"}},{"not":{"selector_matches":".no-prefetch, .no-prefetch a"}}]},"eagerness":"conservative"}]}
</script>
<style>
    .course-curriculum {
      max-width: 900px;
      margin: auto;
      font-family: Arial, sans-serif;
    }

    /* Week */
    .week-title {
      width: 100%;
      background: #2333CB;
      color: #fff;
      padding: 15px;
      border: none;
      text-align: left;
      font-size: 18px;
      cursor: pointer;
      margin-top: 10px;
      overflow: hidden;
      text-wrap: auto;
    }

    button.week-title:hover,
    button.week-title:focus {
      background-color: #1ab69d;
      outline: none;
    }

    .week-content {
      display: none;
      border: 1px solid #ddd;
      padding: 10px;
    }

    /* Day */
    .day-title {
      width: 100%;
      background: #f1f1f1;
      padding: 12px;
      border: none;
      text-align: left;
      font-size: 16px;
      cursor: pointer;
      margin-top: 8px;
      color: #1ab69d;
      border: none;
      text-wrap: auto;
    }

    button.day-title:hover,
    button.day-title:focus {
      background-color: #2333cb;
      outline: none;
    }


    .day-content {
      display: none;
      padding: 10px;
      border-left: 3px solid #2333CB;
      background: #fafafa;
    }

    .curriculum-intro {
      background: #f5f7ff;
      padding: 25px;
      border-radius: 10px;
      margin-bottom: 30px;
    }

    .curriculum-intro h2 {
      margin-bottom: 10px;
      color: #2333CB;
    }

    .curriculum-intro ul {
      padding-left: 20px;
    }

    .week-title {
      background: #2333CB;
      color: #fff;
      padding: 16px;
      font-size: 18px;
      border-radius: 6px;
      text-wrap: auto;
    }

    .day-title {
      background: #eef1ff;
      padding: 12px;
      font-weight: 600;
      border-radius: 4px;
      text-wrap: auto;
    }

    .day-content ul {
      padding-left: 20px;
    }

    .day-content li {
      margin-bottom: 6px;
      color: #000000;
      font-weight: 600;
    }
  </style>
<script type="lazyJs">
    document.addEventListener("DOMContentLoaded", function () {

      // WEEK accordion
      document.querySelectorAll(".week-title").forEach((weekBtn) => {
        weekBtn.addEventListener("click", function () {

          document.querySelectorAll(".week-content").forEach((content) => {
            if (content !== this.nextElementSibling) {
              content.style.display = "none";
            }
          });

          const content = this.nextElementSibling;
          content.style.display = content.style.display === "block" ? "none" : "block";
        });
      });

      // DAY accordion
      document.querySelectorAll(".day-title").forEach((dayBtn) => {
        dayBtn.addEventListener("click", function (e) {
          e.stopPropagation();

          const parentWeek = this.closest(".week-content");

          parentWeek.querySelectorAll(".day-content").forEach((content) => {
            if (content !== this.nextElementSibling) {
              content.style.display = "none";
            }
          });

          const content = this.nextElementSibling;
          content.style.display = content.style.display === "block" ? "none" : "block";
        });
      });

    });
  </script>
<style>

.full-stack-course-curriculum {
    max-width: 900px;
    margin: auto;
    font-family: Arial, sans-serif;
}

/* Module Button */
.fs-module-title {
    width: 100%;
    background: #2333CB;
    color: #fff;
    padding: 16px;
    border: none;
    text-align: left;
    font-size: 18px;
    font-weight: 600;
    cursor: pointer;
    margin-top: 10px;
    border-radius: 6px;
    text-wrap: auto;
}

.fs-module-title:hover,
.fs-module-title:focus {
    background-color: #1ab69d;
    outline: none;
}

/* Days */
.fs-module-days {
    float: right;
    font-size: 14px;
    font-weight: 500;
    opacity: 0.95;
}

/* Module Content */
.fs-module-content {
    display: none;
    border: 1px solid #ddd;
    padding: 15px;
    background: #fafafa;
    border-radius: 0 0 6px 6px;
}

/* List */
.fs-module-content ul {
    margin: 0;
    padding-left: 25px;
}

.fs-module-content li {
    margin-bottom: 7px;
    color: #000;
    font-weight: 600;
}

/* Competency Gate */
.fs-competency-gate {
    margin-top: 15px;
    padding: 12px 15px;
    background: #eef1ff;
    color: #2333CB;
    font-weight: 700;
    border-left: 4px solid #2333CB;
    border-radius: 4px;
}

</style>
<script type="lazyJs">

document.addEventListener("DOMContentLoaded", function () {

    document.querySelectorAll(".fs-module-title").forEach(function (moduleBtn) {

        moduleBtn.addEventListener("click", function () {

            const content = this.nextElementSibling;

            // Close other modules
            document.querySelectorAll(".fs-module-content").forEach(function (item) {
                if (item !== content) {
                    item.style.display = "none";
                }
            });

            // Toggle current module
            content.style.display =
                content.style.display === "block"
                    ? "none"
                    : "block";

        });

    });

});

</script>
<!-- WhatsApp Button -->
<a class="custom-whatsapp-btn" href="https://wa.me/919966188862?text=I'm%20inquiring%20about%20the%20100%%20Placement%20Assistance%20Courses%20for%20freshers" rel="noopener" target="_blank">
<span class="wa-text">Chat with us</span>
<img alt="WhatsApp" class="wa-icon" height="144" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/05/whatsapp.webp" width="144"/>
</a>
<style>
        .custom-whatsapp-btn{
            position:fixed;
            right:30px;
            bottom:30px;
            background:#25D366;
            color:#fff !important;
            text-decoration:none !important;
            display:flex;
            align-items:center;
            gap:12px;
            padding:10px 14px;
            border-radius:50px;
            font-size:18px;
            font-weight:600;
            box-shadow:0 8px 25px rgba(0,0,0,0.25);
            z-index:99999;
            transition:all .3s ease;
            font-family:Arial,sans-serif;
            line-height:1;
        }

        .custom-whatsapp-btn:hover{
            transform:translateY(-3px);
            box-shadow:0 10px 30px rgba(0,0,0,0.35);
        }

        .wa-icon{
            width:30px;
            height:30px;
            object-fit:contain;
            display:block;
        }

        .wa-text{
            white-space:nowrap;
        }

        @media(max-width:768px){

            .custom-whatsapp-btn{
                right:20px;
                bottom:20px;
                padding:12px 18px;
                font-size:18px;
                gap:10px;
            }

            .wa-icon{
                width:34px;
                height:34px;
            }
        }
    </style>
<!-- Facebook Pixel Code -->
<script type="lazyJs">
    !function(f,b,e,v,n,t,s)
    {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
    n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];
    s.parentNode.insertBefore(t,s)}(window,document,'script',
    'https://connect.facebook.net/en_US/fbevents.js');

    fbq('init', '2252261188906129');
    fbq('track', 'PageView');
    </script>
<noscript>
<img height="1" src="https://www.facebook.com/tr?id=2252261188906129&amp;ev=PageView&amp;noscript=1" width="1"/>
</noscript>
<!-- End Facebook Pixel Code -->
<div class="elementor elementor-39732 elementor-location-popup" data-bglz="1" data-elementor-id="39732" data-elementor-post-type="elementor_library" data-elementor-settings='{"a11y_navigation":"yes","timing":[]}' data-elementor-type="popup">
<div class="elementor-element elementor-element-4486ad9 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4486ad9">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-73baf57 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="73baf57" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Choose your <br/>Comfortable place</h2> </div>
</div>
<div class="elementor-element elementor-element-3430b20 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3430b20" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Complete the form to secure your spot. Our team will contact you with course details, orientation steps, and next actions.</p> </div>
</div>
<div class="elementor-element elementor-element-86decf8 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="86decf8" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-3e91421 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3e91421" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan It Solution Campus in Vijayawada" class="attachment-large size-large wp-image-28176" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/vijayawada.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-4c907ac elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4c907ac" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/vijayawada-campus/">Vijayawada</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-079e264 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="079e264" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-4d823c8 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4d823c8" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Hyderabad" class="attachment-large size-large wp-image-28179" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Hyderabad.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-93c1746 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="93c1746" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/hyderabad/">Hyderabad</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-4614e16 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4614e16" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-8e9d746 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8e9d746" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan - Visakhapatnam" class="attachment-large size-large wp-image-28178" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Visakhapatnam.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-21e7765 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="21e7765" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/visakhapatnam-campus/">Visakhapatnam</a></h2> </div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor elementor-25332 elementor-location-popup" data-bglz="1" data-elementor-id="25332" data-elementor-post-type="elementor_library" data-elementor-settings='{"a11y_navigation":"yes","triggers":[],"timing":[]}' data-elementor-type="popup">
<div class="elementor-element elementor-element-777e66d e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="777e66d">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-fcb5fa2 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="fcb5fa2" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Register &amp; Start Your Learning Journey</h2> </div>
</div>
<div class="elementor-element elementor-element-48a3ee8 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="48a3ee8" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Complete the form to secure your spot. Our team will contact you with course details, orientation steps, and next actions.</p> </div>
</div>
<div class="elementor-element elementor-element-a99c31c elementor-button-align-stretch elementor-widget elementor-widget-form" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="a99c31c" data-settings='{"step_next_label":"Next","step_previous_label":"Previous","button_width":"100","step_type":"number_text","step_icon_shape":"circle"}' data-widget_type="form.default">
<div class="elementor-widget-container" data-bglz="1">
<form aria-label="Request Call Back" class="elementor-form" method="post" name="Request Call Back">
<input name="post_id" type="hidden" value="25332"/>
<input name="form_id" type="hidden" value="a99c31c"/>
<input name="referer_title" type="hidden" value="Codegnan: Online &amp; classroom IT training institute (India)"/>
<input name="queried_id" type="hidden" value="23411"/>
<div class="elementor-form-fields-wrapper elementor-labels-above" data-bglz="1">
<div class="elementor-field-type-text elementor-field-group elementor-column elementor-field-group-name elementor-col-100 elementor-field-required elementor-mark-required" data-bglz="1">
<label class="elementor-field-label" for="form-field-name">
								Full Name							</label>
<input class="elementor-field elementor-size-sm elementor-field-textual" id="form-field-name" name="form_fields[name]" placeholder="Enter your full name" required="required" size="1" type="text"/>
</div>
<div class="elementor-field-type-email elementor-field-group elementor-column elementor-field-group-email elementor-col-100 elementor-field-required elementor-mark-required" data-bglz="1">
<label class="elementor-field-label" for="form-field-email">
								Email							</label>
<input class="elementor-field elementor-size-sm elementor-field-textual" id="form-field-email" name="form_fields[email]" placeholder="Enter your email" required="required" size="1" type="email"/>
</div>
<div class="elementor-field-type-telephone elementor-field-group elementor-column elementor-field-group-phoneNumber elementor-col-100 elementor-field-required elementor-mark-required" data-bglz="1">
<label class="elementor-field-label" for="form-field-phoneNumber">
								Mobile Number							</label>
<input class="elementor-field elementor-size-sm elementor-field-telephone elementor-field-textual yee-ltr" data-defcountry="in" data-excludecountries="" data-hide_code="" data-hide_flag="" data-name="phoneNumber" data-onlyct="" data-pre="in|us|gb" data-telephone_search="" data-validation="yes" dir="ltr" id="form-field-phoneNumber" name="change_name_phoneNumber" required="required" type="text"/>
<input class="phone_check" name="form_fields[phoneNumber_check]" onkeydown="return /[0-9]|\(|\)|\+|-|BACKSPACE/i.test(event.key)" type="hidden" value=""/>
</div>
<div class="elementor-field-group elementor-column elementor-field-type-submit elementor-col-100 e-form__buttons" data-bglz="1">
<button class="elementor-button elementor-size-sm" type="submit">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-icon">
<img alt="" data-class="LazyLoad" data-src="https://codegnan.com/wp-content/cache/w3-cache/images/0201491f1e06eafa90300365dcd878b9.svg" height="20" src="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20width='20'%20height='20'%3E%3Crect%20width='100%25'%20height='100%25'%20opacity='0'/%3E%3C/svg%3E" width="20"/> </span>
<span class="elementor-button-text">Request a Callback</span>
</span>
</button>
</div>
</div>
</form>
</div>
</div>
</div>
</div>
</div>
<div class="elementor elementor-28186 elementor-location-popup" data-bglz="1" data-elementor-id="28186" data-elementor-post-type="elementor_library" data-elementor-settings='{"a11y_navigation":"yes","timing":[]}' data-elementor-type="popup">
<div class="elementor-element elementor-element-4486ad9 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4486ad9">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-73baf57 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="73baf57" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Choose your <br/>Comfortable place</h2> </div>
</div>
<div class="elementor-element elementor-element-3430b20 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3430b20" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Complete the form to secure your spot. Our team will contact you with course details, orientation steps, and next actions.</p> </div>
</div>
<div class="elementor-element elementor-element-86decf8 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="86decf8" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-3e91421 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3e91421" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan It Solution Campus in Vijayawada" class="attachment-large size-large wp-image-28176" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/vijayawada.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-4c907ac elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4c907ac" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/full-stack-java-training-course-in-vijayawada/">Vijayawada</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-9ecdd72 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="9ecdd72" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-5661aa7 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5661aa7" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan - Visakhapatnam" class="attachment-large size-large wp-image-28178" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Visakhapatnam.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-7a42939 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7a42939" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/java-full-stack-course-in-visakhapatnam/">Visakhapatnam</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-079e264 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="079e264" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-4d823c8 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4d823c8" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Hyderabad" class="attachment-large size-large wp-image-28179" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Hyderabad.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-93c1746 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="93c1746" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/full-stack-java-training-course-in-hyderabad/">Hyderabad</a></h2> </div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor elementor-28183 elementor-location-popup" data-bglz="1" data-elementor-id="28183" data-elementor-post-type="elementor_library" data-elementor-settings='{"a11y_navigation":"yes","timing":[]}' data-elementor-type="popup">
<div class="elementor-element elementor-element-0b6a4ea e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="0b6a4ea">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-bf69709 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="bf69709" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Choose your <br/>Comfortable place</h2> </div>
</div>
<div class="elementor-element elementor-element-ac238f0 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="ac238f0" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Complete the form to secure your spot. Our team will contact you with course details, orientation steps, and next actions.</p> </div>
</div>
<div class="elementor-element elementor-element-70991d0 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="70991d0" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-f64cb29 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f64cb29" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan It Solution Campus in Vijayawada" class="attachment-large size-large wp-image-28176" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/vijayawada.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-13b72ae elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="13b72ae" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/python-full-stack-training-course-in-vijayawada/">Vijayawada</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-578cd27 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="578cd27" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-6faf55a elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="6faf55a" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan - Visakhapatnam" class="attachment-large size-large wp-image-28178" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Visakhapatnam.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-2cec19d elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2cec19d" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/python-full-stack-course-in-visakhapatnam/">Visakhapatnam</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-7d8a1d7 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="7d8a1d7" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-294a505 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="294a505" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Hyderabad" class="attachment-large size-large wp-image-28179" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Hyderabad.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-032f0aa elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="032f0aa" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/python-full-stack-developer-course-in-hyderabad/">Hyderabad</a></h2> </div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor elementor-30491 elementor-location-popup" data-bglz="1" data-elementor-id="30491" data-elementor-post-type="elementor_library" data-elementor-settings='{"a11y_navigation":"yes","timing":[]}' data-elementor-type="popup">
<div class="elementor-element elementor-element-4486ad9 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4486ad9">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-73baf57 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="73baf57" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Choose your <br/>Comfortable place</h2> </div>
</div>
<div class="elementor-element elementor-element-3430b20 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3430b20" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Complete the form to secure your spot. Our team will contact you with course details, orientation steps, and next actions.</p> </div>
</div>
<div class="elementor-element elementor-element-86decf8 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="86decf8" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-3e91421 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3e91421" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan It Solution Campus in Vijayawada" class="attachment-large size-large wp-image-28176" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/vijayawada.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-4c907ac elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4c907ac" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/data-analytics-course-in-vijayawada/">Vijayawada</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-9ecdd72 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="9ecdd72" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-5661aa7 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="5661aa7" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan - Visakhapatnam" class="attachment-large size-large wp-image-28178" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Visakhapatnam.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-7a42939 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="7a42939" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/data-analytics-course-in-visakhapatnam/">Visakhapatnam</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-079e264 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="079e264" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-4d823c8 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4d823c8" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Hyderabad" class="attachment-large size-large wp-image-28179" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Hyderabad.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-93c1746 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="93c1746" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/data-analytics-course-in-hyderabad/">Hyderabad</a></h2> </div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor elementor-42162 elementor-location-popup" data-bglz="1" data-elementor-id="42162" data-elementor-post-type="elementor_library" data-elementor-settings='{"a11y_navigation":"yes","timing":[]}' data-elementor-type="popup">
<div class="elementor-element elementor-element-4486ad9 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="4486ad9">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-73baf57 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="73baf57" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Choose your <br/>Comfortable place</h2> </div>
</div>
<div class="elementor-element elementor-element-3430b20 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3430b20" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Complete the form to secure your spot. Our team will contact you with course details, orientation steps, and next actions.</p> </div>
</div>
<div class="elementor-element elementor-element-86decf8 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="86decf8" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-3e91421 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="3e91421" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan It Solution Campus in Vijayawada" class="attachment-large size-large wp-image-28176" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/vijayawada.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-4c907ac elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4c907ac" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/courses/data-science-with-agentic-ai-course-in-vijayawada/">Vijayawada</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-079e264 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="079e264" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-4d823c8 elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="4d823c8" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Hyderabad" class="attachment-large size-large wp-image-28179" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Hyderabad.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-93c1746 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="93c1746" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/courses/data-science-with-agentic-ai-course-in-hyderabad/">Hyderabad</a></h2> </div>
</div>
</div>
<div class="elementor-element elementor-element-e476ca8 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="e476ca8" data-settings='{"background_background":"classic"}'>
<div class="elementor-element elementor-element-485932e elementor-widget elementor-widget-image" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="485932e" data-widget_type="image.default">
<div class="elementor-widget-container" data-bglz="1">
<img alt="Codegnan - Visakhapatnam" class="attachment-large size-large wp-image-28178" height="79" loading="lazy" src="https://codegnan.com/wp-content/uploads/2026/03/Visakhapatnam.png" width="85"/> </div>
</div>
<div class="elementor-element elementor-element-2a21379 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2a21379" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default"><a href="/courses/data-science-with-agentic-ai-course-in-visakhapatnam/">Visakhapatnam</a></h2> </div>
</div>
</div>
</div>
</div>
</div>
<div class="elementor elementor-54886 elementor-location-popup" data-bglz="1" data-elementor-id="54886" data-elementor-post-type="elementor_library" data-elementor-settings='{"a11y_navigation":"yes","triggers":{"page_load_delay":5,"page_load":"yes"},"timing":{"times":"yes","times_times":3}}' data-elementor-type="popup">
<div class="elementor-element elementor-element-0cdd2a2 e-flex e-con-boxed e-con e-parent" data-bglz="1" data-e-type="container" data-element_type="container" data-id="0cdd2a2">
<div class="e-con-inner" data-bglz="1">
<div class="elementor-element elementor-element-97d3e75 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="97d3e75" data-settings='{"background_background":"gradient"}'>
<div class="elementor-element elementor-element-06f3818 elementor-widget__width-auto elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="06f3818" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">New Batch Starting Soon</h2> </div>
</div>
<div class="elementor-element elementor-element-1ad3001 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="1ad3001" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Not sure which course gets you hired? Ask an expert.</h2> </div>
</div>
<div class="elementor-element elementor-element-01d0227 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="01d0227" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Get the full course syllabus, plus a free 1:1 counselling call with free, next batch dates and the right program for your background. No obligation. </p> </div>
</div>
<div class="elementor-element elementor-element-83e66aa e-con-full e-grid e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="83e66aa">
<div class="elementor-element elementor-element-8e97962 elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="8e97962" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							4384+						</span>
</h3>
<p class="elementor-icon-box-description">
						Students placed since 2018					</p>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-2417db9 elementor-widget elementor-widget-icon-box" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="2417db9" data-widget_type="icon-box.default">
<div class="elementor-widget-container" data-bglz="1">
<div class="elementor-icon-box-wrapper" data-bglz="1">
<div class="elementor-icon-box-content" data-bglz="1">
<h3 class="elementor-icon-box-title">
<span>
							4.8 ★						</span>
</h3>
<p class="elementor-icon-box-description">
						2932 Google Review  					</p>
</div>
</div>
</div>
</div>
</div>
<div class="elementor-element elementor-element-0c09798 elementor-icon-list--layout-traditional elementor-list-item-link-full_width elementor-widget elementor-widget-icon-list" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="0c09798" data-widget_type="icon-list.default">
<div class="elementor-widget-container" data-bglz="1">
<ul class="elementor-icon-list-items">
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-check"></i> </span>
<span class="elementor-icon-list-text">Real projects + mock interviews</span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-check"></i> </span>
<span class="elementor-icon-list-text">Placement assistance till you're hire</span>
</li>
<li class="elementor-icon-list-item">
<span class="elementor-icon-list-icon">
<i aria-hidden="true" class="fas fa-check"></i> </span>
<span class="elementor-icon-list-text">No coding background needed</span>
</li>
</ul>
</div>
</div>
<div class="elementor-element elementor-element-f3201e0 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="f3201e0" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Vijayawada . Hyderabad . Visakhapatnam . Online</p> </div>
</div>
</div>
<div class="elementor-element elementor-element-2afedc3 e-con-full e-flex e-con e-child" data-bglz="1" data-e-type="container" data-element_type="container" data-id="2afedc3">
<div class="elementor-element elementor-element-9a73db5 elementor-widget elementor-widget-heading" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="9a73db5" data-widget_type="heading.default">
<div class="elementor-widget-container" data-bglz="1">
<h2 class="elementor-heading-title elementor-size-default">Get the Syllabus, fees and next batch dates</h2> </div>
</div>
<div class="elementor-element elementor-element-b211fd2 elementor-widget elementor-widget-text-editor" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="b211fd2" data-widget_type="text-editor.default">
<div class="elementor-widget-container" data-bglz="1">
<p>Take 20 seconds. A counsellor will call you with fees and batch dates.</p> </div>
</div>
<div class="elementor-element elementor-element-419358a elementor-button-align-stretch elementor-widget elementor-widget-form" data-bglz="1" data-e-type="widget" data-element_type="widget" data-id="419358a" data-settings='{"step_next_label":"Next","step_previous_label":"Previous","button_width":"100","step_type":"number_text","step_icon_shape":"circle"}' data-widget_type="form.default">
<div class="elementor-widget-container" data-bglz="1">
<form aria-label="global-popup" class="elementor-form" method="post" name="global-popup">
<input name="post_id" type="hidden" value="54886"/>
<input name="form_id" type="hidden" value="419358a"/>
<input name="referer_title" type="hidden" value="Software Testing Course in Vijayawada With 100% Placement"/>
<input name="queried_id" type="hidden" value="15576"/>
<div class="elementor-form-fields-wrapper elementor-labels-above" data-bglz="1">
<div class="elementor-field-type-text elementor-field-group elementor-column elementor-field-group-name elementor-col-50 elementor-field-required elementor-mark-required" data-bglz="1">
<label class="elementor-field-label" for="form-field-name">
								Full Name							</label>
<input class="elementor-field elementor-size-sm elementor-field-textual" id="form-field-name" name="form_fields[name]" placeholder="Your name" required="required" size="1" type="text"/>
</div>
<div class="elementor-field-type-telephone elementor-field-group elementor-column elementor-field-group-phoneNumber elementor-col-50 elementor-field-required elementor-mark-required" data-bglz="1">
<label class="elementor-field-label" for="form-field-phoneNumber">
								WhatsApp Number							</label>
<input class="elementor-field elementor-size-sm elementor-field-telephone elementor-field-textual yee-ltr" data-defcountry="in" data-excludecountries="" data-hide_code="" data-hide_flag="" data-name="phoneNumber" data-onlyct="" data-pre="in|us|gb" data-telephone_search="" data-validation="yes" dir="ltr" id="form-field-phoneNumber" name="change_name_phoneNumber" required="required" type="text"/>
<input class="phone_check" name="form_fields[phoneNumber_check]" onkeydown="return /[0-9]|\(|\)|\+|-|BACKSPACE/i.test(event.key)" type="hidden" value=""/>
</div>
<div class="elementor-field-type-select elementor-field-group elementor-column elementor-field-group-course elementor-col-100 elementor-field-required elementor-mark-required" data-bglz="1">
<label class="elementor-field-label" for="form-field-course">
								Course you're interested in							</label>
<div class="elementor-field elementor-select-wrapper remove-before" data-bglz="1">
<div class="select-caret-down-wrapper" data-bglz="1">
<i aria-hidden="true" class="eicon-caret-down"></i> </div>
<select class="elementor-field-textual elementor-size-sm" id="form-field-course" name="form_fields[course]" required="required">
<option value="Java Full Stack">Java Full Stack</option>
<option value="Python Full Stack">Python Full Stack</option>
<option value="Data Analytics">Data Analytics</option>
<option value="Data Science with AI">Data Science with AI</option>
<option value="Other">Other</option>
<option value=""></option>
</select>
</div>
</div>
<div class="elementor-field-type-select elementor-field-group elementor-column elementor-field-group-currently elementor-col-100 elementor-field-required elementor-mark-required" data-bglz="1">
<label class="elementor-field-label" for="form-field-currently">
								I'm currently 							</label>
<div class="elementor-field elementor-select-wrapper remove-before" data-bglz="1">
<div class="select-caret-down-wrapper" data-bglz="1">
<i aria-hidden="true" class="eicon-caret-down"></i> </div>
<select class="elementor-field-textual elementor-size-sm" id="form-field-currently" name="form_fields[currently]" required="required">
<option value="B.Tech 1st-3rd year">B.Tech 1st-3rd year</option>
<option value="Final-year Student">Final-year Student</option>
<option value="Graduate / Job Seeker">Graduate / Job Seeker</option>
<option value="Working / Career Break">Working / Career Break</option>
</select>
</div>
</div>
<div class="elementor-field-type-radio elementor-field-group elementor-column elementor-field-group-preferred_location elementor-col-100 elementor-field-required elementor-mark-required" data-bglz="1">
<label class="elementor-field-label" for="form-field-preferred_location">
								Preferred Campus							</label>
<div class="elementor-field-subgroup elementor-subgroup-inline" data-bglz="1"><span class="elementor-field-option"><input id="form-field-preferred_location-0" name="form_fields[preferred_location]" required="required" type="radio" value="Vijayawada"/> <label for="form-field-preferred_location-0">Vijayawada</label></span><span class="elementor-field-option"><input id="form-field-preferred_location-1" name="form_fields[preferred_location]" required="required" type="radio" value="Hyderabad"/> <label for="form-field-preferred_location-1">Hyderabad</label></span><span class="elementor-field-option"><input id="form-field-preferred_location-2" name="form_fields[preferred_location]" required="required" type="radio" value="Visakhapatnam"/> <label for="form-field-preferred_location-2">Visakhapatnam</label></span><span class="elementor-field-option"><input id="form-field-preferred_location-3" name="form_fields[preferred_location]" required="required" type="radio" value="Online"/> <label for="form-field-preferred_location-3">Online</label></span></div> </div>
<div class="elementor-field-type-radio elementor-field-group elementor-column elementor-field-group-field_7dae623 elementor-col-100 elementor-field-required elementor-mark-required" data-bglz="1">
<div class="elementor-field-subgroup" data-bglz="1"><span class="elementor-field-option"><input id="form-field-field_7dae623-0" name="form_fields[field_7dae623]" required="required" type="radio" value="I agree to be contacted by Codegnan on call and WhatsApp about the courses. "/> <label for="form-field-field_7dae623-0">I agree to be contacted by Codegnan on call and WhatsApp about the courses. </label></span></div> </div>
<div class="elementor-field-group elementor-column elementor-field-type-submit elementor-col-100 e-form__buttons" data-bglz="1">
<button class="elementor-button elementor-size-sm" type="submit">
<span class="elementor-button-content-wrapper">
<span class="elementor-button-text">Submit</span>
</span>
</button>
</div>
</div>
</form>
</div>
</div>
</div>
</div>
</div>
</div>
<script type="lazyJs">
				( () => {
					const lazyloadRunObserver = () => {
						const lazyloadBackgrounds = document.querySelectorAll( `.e-con.e-parent:not(.e-lazyloaded)` );
						const lazyloadBackgroundObserver = new IntersectionObserver( ( entries ) => {
							entries.forEach( ( entry ) => {
								if ( entry.isIntersecting ) {
									let lazyloadBackground = entry.target;
									if( lazyloadBackground ) {
										lazyloadBackground.classList.add( 'e-lazyloaded' );
									}
									lazyloadBackgroundObserver.unobserve( entry.target );
								}
							});
						}, { rootMargin: '200px 0px 200px 0px' } );
						lazyloadBackgrounds.forEach( ( lazyloadBackground ) => {
							lazyloadBackgroundObserver.observe( lazyloadBackground );
						} );
					};
					const events = [
						'DOMContentLoaded',
						'elementor/lazyload/observe',
					];
					events.forEach( ( event ) => {
						document.addEventListener( event, lazyloadRunObserver );
					} );
				} )();
			</script>
<link as="style" data-no-defer="1" data-no-minify="1" data-no-optimize="1" data-noptimize="1" href="https://codegnan.com/wp-content/uploads/trustindex-google-widget.css?1797001545" id="trustindex-widget-css-31d1523303d2b525dc82c8c24ecf840a-css" media="all" rel="preload"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28416mob.css" id="elementor-post-28416-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-35250mob.css" id="elementor-post-35250-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-25729mob.css" id="elementor-post-25729-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-nested-carousel.minmob.css" id="widget-nested-carousel-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-29234mob.css" id="elementor-post-29234-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28214mob.css" id="elementor-post-28214-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28146mob.css" id="elementor-post-28146-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor-pro/assets/css/widget-post-info.minmob.css" id="widget-post-info-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/lib/font-awesome/css/regular.minmob.css" id="elementor-icons-fa-regular-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/elementor/assets/css/widget-divider.minmob.css" id="widget-divider-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/uploads/elementor/css/post-28236mob.css" id="elementor-post-28236-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/telephone-field-for-elementor-forms/lib/css/intlTelInput.minmob.css" id="intlTelInput-css" media="all" rel="stylesheet"/>
<link data-css="1" href="https://codegnan.com/wp-content/cache/w3-cache/css/205/wp-content/plugins/telephone-field-for-elementor-forms/lib/css/elementor-telmob.css" id="elementor_tel-css" media="all" rel="stylesheet"/>
<script id="cg-login-js-extra" type="lazyJs">
var cg_login = {"ajax_url":"https://codegnan.com/wp-admin/admin-ajax.php"};
//# sourceURL=cg-login-js-extra
</script>
<script id="cg-login-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/themes/hello-theme-child-master/js/cg-login.js" type="lazyJs"></script>
<script id="cg-tracking-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/themes/hello-theme-child-master/js/lead-tracking.js" type="lazyJs"></script>
<script id="cg-blog-search-js-extra" type="lazyJs">
var cgSearch = {"ajaxurl":"https://codegnan.com/wp-admin/admin-ajax.php"};
//# sourceURL=cg-blog-search-js-extra
</script>
<script id="cg-blog-search-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/themes/hello-theme-child-master/js/blog-search.js" type="lazyJs"></script>
<script id="hello-theme-frontend-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/themes/hello-elementor/assets/js/hello-frontend.js" type="lazyJs"></script>
<script id="elementor-webpack-runtime-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor/assets/js/webpack.runtime.min.js" type="lazyJs"></script>
<script id="elementor-frontend-modules-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor/assets/js/frontend-modules.min.js" type="lazyJs"></script>
<script id="jquery-ui-core-js-before" type="lazyJs">
jQuery.uiBackCompat = true;
//# sourceURL=jquery-ui-core-js-before
</script>
<script id="jquery-ui-core-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-includes/js/jquery/ui/core.min.js" type="lazyJs"></script>
<script id="elementor-frontend-js-before" type="lazyJs">
var elementorFrontendConfig = {"environmentMode":{"edit":false,"wpPreview":false,"isScriptDebug":false},"i18n":{"shareOnFacebook":"Share on Facebook","shareOnX":"Share on X","pinIt":"Pin it","download":"Download","downloadImage":"Download image","fullscreen":"Fullscreen","zoom":"Zoom","share":"Share","playVideo":"Play Video","previous":"Previous","next":"Next","close":"Close","a11yCarouselPrevSlideMessage":"Previous slide","a11yCarouselNextSlideMessage":"Next slide","a11yCarouselFirstSlideMessage":"This is the first slide","a11yCarouselLastSlideMessage":"This is the last slide","a11yCarouselPaginationBulletMessage":"Go to slide"},"is_rtl":false,"breakpoints":{"xs":0,"sm":480,"md":768,"lg":1025,"xl":1440,"xxl":1600},"responsive":{"breakpoints":{"mobile":{"label":"Mobile Portrait","value":767,"default_value":767,"direction":"max","is_enabled":true},"mobile_extra":{"label":"Mobile Landscape","value":880,"default_value":880,"direction":"max","is_enabled":false},"tablet":{"label":"Tablet Portrait","value":1024,"default_value":1024,"direction":"max","is_enabled":true},"tablet_extra":{"label":"Tablet Landscape","value":1200,"default_value":1200,"direction":"max","is_enabled":false},"laptop":{"label":"Laptop","value":1366,"default_value":1366,"direction":"max","is_enabled":false},"widescreen":{"label":"Widescreen","value":1620,"default_value":2400,"direction":"min","is_enabled":false}},"hasCustomBreakpoints":false},"version":"4.4.3","is_static":false,"experimentalFeatures":{"additional_custom_breakpoints":true,"container":true,"theme_builder_v2":true,"hello-theme-header-footer":true,"e_mcp_revision_snapshots":true,"nested-elements":true,"e_atomic_elements":true,"e_opt_in_v4":true,"import-export-customization":true,"e_pro_atomic_form":true,"e_pro_collection_loop":true},"urls":{"assets":"https:\/\/codegnan.com\/wp-content\/plugins\/elementor\/assets\/","ajaxurl":"https:\/\/codegnan.com\/wp-admin\/admin-ajax.php","uploadUrl":"https:\/\/codegnan.com\/wp-content\/uploads"},"nonces":{"floatingButtonsClickTracking":"0458d09a30","atomicFormsSendForm":"a144f99d6c"},"swiperClass":"swiper","settings":{"page":[],"editorPreferences":[]},"kit":{"active_breakpoints":["viewport_mobile","viewport_tablet"],"global_image_lightbox":"yes","lightbox_enable_counter":"yes","lightbox_enable_fullscreen":"yes","lightbox_enable_zoom":"yes","lightbox_enable_share":"yes","lightbox_title_src":"title","lightbox_description_src":"description","hello_header_logo_type":"logo","hello_header_menu_layout":"horizontal","hello_footer_logo_type":"logo"},"post":{"id":23411,"title":"Codegnan%3A%20Online%20%26%20classroom%C2%A0IT%20training%20institute%20%28India%29","excerpt":"","featuredImage":"https:\/\/codegnan.com\/wp-content\/uploads\/2026\/05\/codegnan-students-placed.png"}};
//# sourceURL=elementor-frontend-js-before
</script>
<script id="elementor-frontend-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor/assets/js/frontend.min.js" type="lazyJs"></script>
<script id="smartmenus-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor-pro/assets/lib/smartmenus/jquery.smartmenus.min.js" type="lazyJs"></script>
<script id="jquery-numerator-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor/assets/lib/jquery-numerator/jquery-numerator.min.js" type="lazyJs"></script>
<script id="swiper-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor/assets/lib/swiper/v8/swiper.min.js" type="lazyJs"></script>
<script id="lottie-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor-pro/assets/lib/lottie/lottie.min.js" type="lazyJs"></script>
<script id="imagesloaded-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-includes/js/imagesloaded.min.js" type="lazyJs"></script>
<script async="" data-ccm-injected="1" data-wp-strategy="async" id="trustindex-loader-js-js" src="https://cdn.trustindex.io/loader.js" type="lazyJs"></script>
<script id="wp-hooks-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-includes/js/dist/hooks.min.js" type="lazyJs"></script>
<script id="wp-i18n-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-includes/js/dist/i18n.min.js" type="lazyJs"></script>
<script id="wp-i18n-js-after" type="lazyJs">
wp.i18n.setLocaleData( { 'text direction\u0004ltr': [ 'ltr' ] } );
//# sourceURL=wp-i18n-js-after
</script>
<script id="elementor-pro-frontend-js-before" type="lazyJs">
var ElementorProFrontendConfig = {"ajaxurl":"https:\/\/codegnan.com\/wp-admin\/admin-ajax.php","nonce":"803bae564a","urls":{"assets":"https:\/\/codegnan.com\/wp-content\/plugins\/elementor-pro\/assets\/","rest":"https:\/\/codegnan.com\/wp-json\/"},"settings":{"lazy_load_background_images":true},"popup":{"hasPopUps":true},"shareButtonsNetworks":{"facebook":{"title":"Facebook","has_counter":true},"twitter":{"title":"Twitter"},"linkedin":{"title":"LinkedIn","has_counter":true},"pinterest":{"title":"Pinterest","has_counter":true},"reddit":{"title":"Reddit","has_counter":true},"vk":{"title":"VK","has_counter":true},"odnoklassniki":{"title":"OK","has_counter":true},"tumblr":{"title":"Tumblr"},"digg":{"title":"Digg"},"skype":{"title":"Skype"},"stumbleupon":{"title":"StumbleUpon","has_counter":true},"mix":{"title":"Mix"},"telegram":{"title":"Telegram"},"pocket":{"title":"Pocket","has_counter":true},"xing":{"title":"XING","has_counter":true},"whatsapp":{"title":"WhatsApp"},"email":{"title":"Email"},"print":{"title":"Print"},"x-twitter":{"title":"X"},"threads":{"title":"Threads"}},"facebook_sdk":{"lang":"en_US","app_id":""},"lottie":{"defaultAnimationUrl":"https:\/\/codegnan.com\/wp-content\/plugins\/elementor-pro\/modules\/lottie\/assets\/animations\/default.json"}};
//# sourceURL=elementor-pro-frontend-js-before
</script>
<script id="elementor-pro-frontend-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor-pro/assets/js/frontend.min.js" type="lazyJs"></script>
<script id="pro-elements-handlers-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/elementor-pro/assets/js/elements-handlers.min.js" type="lazyJs"></script>
<script id="intlTelInput_elementor-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/telephone-field-for-elementor-forms/lib/js/intlTelInput-jquery.js" type="lazyJs"></script>
<script id="elementor_tel-js-extra" type="lazyJs">
var elementor_tel = {"utilsScript":"https://codegnan.com/wp-content/plugins/telephone-field-for-elementor-forms/lib/js/utils_new.js"};
//# sourceURL=elementor_tel-js-extra
</script>
<script id="elementor_tel-js" src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/plugins/telephone-field-for-elementor-forms/lib/js/elementor_tel.js" type="lazyJs"></script>
<script id="wp-emoji-settings" type="application/json">
{"baseUrl":"https://s.w.org/images/core/emoji/17.0.2/72x72/","ext":".png","svgUrl":"https://s.w.org/images/core/emoji/17.0.2/svg/","svgExt":".svg","source":{"concatemoji":"https://codegnan.com/wp-includes/js/wp-emoji-release.min.js?ver=7.2"}}
</script>
<script data-w3-type="module" type="lazyJs">
/*! This file is auto-generated */
var e="script#wp-emoji-settings",t=document.querySelector(e);if(!(t instanceof HTMLScriptElement))throw new Error("Element missing: "+e);const o=JSON.parse(t.text),s=(window._wpemojiSettings=o,"wpEmojiSettingsSupports"),i=["flag","emoji"];function c(e){try{var t={supportTests:e,timestamp:(new Date).valueOf()};sessionStorage.setItem(s,JSON.stringify(t))}catch(e){}}function p(e,t,n){e.clearRect(0,0,e.canvas.width,e.canvas.height),e.fillText(t,0,0);t=new Uint32Array(e.getImageData(0,0,e.canvas.width,e.canvas.height).data);e.clearRect(0,0,e.canvas.width,e.canvas.height),e.fillText(n,0,0);const r=new Uint32Array(e.getImageData(0,0,e.canvas.width,e.canvas.height).data);return t.every((e,t)=>e===r[t])}function f(e,t){e.clearRect(0,0,e.canvas.width,e.canvas.height),e.fillText(t,0,0);var n=e.getImageData(16,16,1,1);for(let e=0;e<n.data.length;e++)if(0!==n.data[e])return!1;return!0}function u(e,t,n,r){switch(t){case"flag":return n(e,"\ud83c\udff3\ufe0f\u200d\u26a7\ufe0f","\ud83c\udff3\ufe0f\u200b\u26a7\ufe0f")?!1:!n(e,"\ud83c\udde8\ud83c\uddf6","\ud83c\udde8\u200b\ud83c\uddf6")&&!n(e,"\ud83c\udff4\udb40\udc67\udb40\udc62\udb40\udc65\udb40\udc6e\udb40\udc67\udb40\udc7f","\ud83c\udff4\u200b\udb40\udc67\u200b\udb40\udc62\u200b\udb40\udc65\u200b\udb40\udc6e\u200b\udb40\udc67\u200b\udb40\udc7f");case"emoji":return!r(e,"\ud83e\udec8")}}function l(e,t,n,r){let a;if(!(a=("undefined"!=typeof WorkerGlobalScope&&self instanceof WorkerGlobalScope?new OffscreenCanvas(300,150):document.createElement("canvas")).getContext("2d",{willReadFrequently:!0})))throw new Error("Unable to obtain a 2D context for the emoji support tests.");a.textBaseline="top",a.font="600 32px Arial";const o={};return e.forEach(e=>{o[e]=t(a,e,n,r)}),o}function g(e){var t=document.createElement("script");t.src=e,t.defer=!0,document.head.appendChild(t)}o.supports={everything:!0,everythingExceptFlag:!0},new Promise(t=>{var e=function(){try{var e=sessionStorage.getItem(s);if(null===e)return null;var t=JSON.parse(e);if("object"==typeof t&&"number"==typeof t.timestamp&&(new Date).valueOf()<t.timestamp+604800&&"object"==typeof t.supportTests)return t.supportTests}catch(e){}return null}();if(e)t(e);else{if("undefined"!=typeof Worker&&"undefined"!=typeof OffscreenCanvas&&"undefined"!=typeof URL&&"function"==typeof URL.createObjectURL&&"undefined"!=typeof Blob)try{var n="postMessage("+l.toString()+"("+[JSON.stringify(i),u.toString(),p.toString(),f.toString()].join(",")+"));",r=new Blob([n],{type:"text/javascript"});const a=new Worker(URL.createObjectURL(r),{name:"wpTestEmojiSupports"});return void(a.onmessage=e=>{c(e.data),a.terminate(),t(e.data)})}catch(e){}e=l(i,u,p,f);c(e),t(e)}}).then(e=>{for(const a in e){var t=a,n=e[t];o.supports[t]=n,o.supports.everything=o.supports.everything&&n,"flag"!==t&&(o.supports.everythingExceptFlag=o.supports.everythingExceptFlag&&n)}var r;o.supports.everythingExceptFlag=o.supports.everythingExceptFlag&&!o.supports.flag,o.supports.everything||((r=o.source||{}).concatemoji?g(r.concatemoji):r.wpemoji&&r.twemoji&&(g(r.twemoji),g(r.wpemoji)))});
//# sourceURL=https://codegnan.com/wp-includes/js/wp-emoji-loader.min.js
</script>
<script src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/themes/hello-theme-child-master/swiper-bundle.min.js" type="lazyJs"></script>
<script type="lazyJs">

	var swiper = new Swiper(".swiper-testimonial-slider-wrapper", {
    effect: "coverflow",
    grabCursor: true,
    centeredSlides: true,
    coverflowEffect: {
        rotate: 0,
        stretch: 0,
        depth: 100,
        modifier: 3,
        slideShadows: true
    },
    loop: true,
    pagination: {
        el: ".swiper-pagination",
        clickable: true
    },
    breakpoints: {
        640: {
            slidesPerView: 1
        },
        767: {
            slidesPerView: 2
        },
        1024: {
            slidesPerView: 3
        },
        1560: {
            slidesPerView: 3
        }
    }
});


</script>
<script type="lazyJs">
    var readBtn = document.querySelector('.myBtn'); 
    var dots = document.querySelector(".dots");
    var moreText = document.querySelector(".more");
    var btnText = document.querySelector(".myBtn");

    readBtn.addEventListener('click', function(){
      if (dots.style.display === "none") {
      dots.style.display = "inline";
      btnText.innerHTML = "Read more";
      moreText.style.display = "none";
    } else {
      dots.style.display = "none";
      btnText.innerHTML = "Read less";
      moreText.style.display = "inline";
    }

    })
  </script>
<script id="wp-emoji-settings" type="application/json">
{"baseUrl":"https://s.w.org/images/core/emoji/17.0.2/72x72/","ext":".png","svgUrl":"https://s.w.org/images/core/emoji/17.0.2/svg/","svgExt":".svg","source":{"concatemoji":"https://codegnan.com/wp-includes/js/wp-emoji-release.min.js?ver=7.2"}}
</script>
<script data-w3-type="module" type="lazyJs">
/*! This file is auto-generated */
var e="script#wp-emoji-settings",t=document.querySelector(e);if(!(t instanceof HTMLScriptElement))throw new Error("Element missing: "+e);const o=JSON.parse(t.text),s=(window._wpemojiSettings=o,"wpEmojiSettingsSupports"),i=["flag","emoji"];function c(e){try{var t={supportTests:e,timestamp:(new Date).valueOf()};sessionStorage.setItem(s,JSON.stringify(t))}catch(e){}}function p(e,t,n){e.clearRect(0,0,e.canvas.width,e.canvas.height),e.fillText(t,0,0);t=new Uint32Array(e.getImageData(0,0,e.canvas.width,e.canvas.height).data);e.clearRect(0,0,e.canvas.width,e.canvas.height),e.fillText(n,0,0);const r=new Uint32Array(e.getImageData(0,0,e.canvas.width,e.canvas.height).data);return t.every((e,t)=>e===r[t])}function f(e,t){e.clearRect(0,0,e.canvas.width,e.canvas.height),e.fillText(t,0,0);var n=e.getImageData(16,16,1,1);for(let e=0;e<n.data.length;e++)if(0!==n.data[e])return!1;return!0}function u(e,t,n,r){switch(t){case"flag":return n(e,"\ud83c\udff3\ufe0f\u200d\u26a7\ufe0f","\ud83c\udff3\ufe0f\u200b\u26a7\ufe0f")?!1:!n(e,"\ud83c\udde8\ud83c\uddf6","\ud83c\udde8\u200b\ud83c\uddf6")&&!n(e,"\ud83c\udff4\udb40\udc67\udb40\udc62\udb40\udc65\udb40\udc6e\udb40\udc67\udb40\udc7f","\ud83c\udff4\u200b\udb40\udc67\u200b\udb40\udc62\u200b\udb40\udc65\u200b\udb40\udc6e\u200b\udb40\udc67\u200b\udb40\udc7f");case"emoji":return!r(e,"\ud83e\udec8")}}function l(e,t,n,r){let a;if(!(a=("undefined"!=typeof WorkerGlobalScope&&self instanceof WorkerGlobalScope?new OffscreenCanvas(300,150):document.createElement("canvas")).getContext("2d",{willReadFrequently:!0})))throw new Error("Unable to obtain a 2D context for the emoji support tests.");a.textBaseline="top",a.font="600 32px Arial";const o={};return e.forEach(e=>{o[e]=t(a,e,n,r)}),o}function g(e){var t=document.createElement("script");t.src=e,t.defer=!0,document.head.appendChild(t)}o.supports={everything:!0,everythingExceptFlag:!0},new Promise(t=>{var e=function(){try{var e=sessionStorage.getItem(s);if(null===e)return null;var t=JSON.parse(e);if("object"==typeof t&&"number"==typeof t.timestamp&&(new Date).valueOf()<t.timestamp+604800&&"object"==typeof t.supportTests)return t.supportTests}catch(e){}return null}();if(e)t(e);else{if("undefined"!=typeof Worker&&"undefined"!=typeof OffscreenCanvas&&"undefined"!=typeof URL&&"function"==typeof URL.createObjectURL&&"undefined"!=typeof Blob)try{var n="postMessage("+l.toString()+"("+[JSON.stringify(i),u.toString(),p.toString(),f.toString()].join(",")+"));",r=new Blob([n],{type:"text/javascript"});const a=new Worker(URL.createObjectURL(r),{name:"wpTestEmojiSupports"});return void(a.onmessage=e=>{c(e.data),a.terminate(),t(e.data)})}catch(e){}e=l(i,u,p,f);c(e),t(e)}}).then(e=>{for(const a in e){var t=a,n=e[t];o.supports[t]=n,o.supports.everything=o.supports.everything&&n,"flag"!==t&&(o.supports.everythingExceptFlag=o.supports.everythingExceptFlag&&n)}var r;o.supports.everythingExceptFlag=o.supports.everythingExceptFlag&&!o.supports.flag,o.supports.everything||((r=o.source||{}).concatemoji?g(r.concatemoji):r.wpemoji&&r.twemoji&&(g(r.twemoji),g(r.wpemoji)))});
//# sourceURL=https://codegnan.com/wp-includes/js/wp-emoji-loader.min.js
</script>
<div aria-label="Ready to Build the Skills Employers Are Looking For?" class="codegnan-sticky-cta codegnan-sticky-cta--website" id="codegnan-sticky-cta" role="complementary">
<div class="codegnan-sticky-cta__inner" data-bglz="1">
<!-- =================================================
                 CONTENT
            ================================================== -->
<div class="codegnan-sticky-cta__content" data-bglz="1">
<!-- Badge -->
<div class="codegnan-sticky-cta__badge" data-bglz="1">
<span class="codegnan-sticky-cta__dot"></span>

                    Build Your Career
                </div>
<!-- Desktop / Tablet Title -->
<h2 class="codegnan-sticky-cta__title codegnan-sticky-cta__title--desktop">

                    Ready to Build the Skills Employers Are Looking For?
                </h2>
<!-- Mobile Title -->
<h2 class="codegnan-sticky-cta__title codegnan-sticky-cta__title--mobile">

                    Ready to Build the Skills Employers Are Looking For?
                </h2>
<!-- Description -->
<p class="codegnan-sticky-cta__description">

                    Learn in-demand technologies with industry-focused courses, hands-on projects, expert guidance, and career support.
                </p>
</div>
<!-- =================================================
                 CTA BUTTONS
            ================================================== -->
<div class="codegnan-sticky-cta__actions" data-bglz="1">
<!-- PRIMARY CTA -->
<a class="codegnan-sticky-cta__button codegnan-sticky-cta__button--primary" href="https://codegnan.com/job-accelerator-program/">

                    Explore Courses
                    <span aria-hidden="true">→</span>
</a>
<!-- SECONDARY CTA -->
<a class="codegnan-sticky-cta__button codegnan-sticky-cta__button--secondary" href="/contact-us/">

                        Talk to an Expert
                        <span aria-hidden="true">→</span>
</a>
</div>
<!-- =================================================
                 CLOSE BUTTON
            ================================================== -->
<button aria-label="Close CTA" class="codegnan-sticky-cta__close" type="button">
<span aria-hidden="true">×</span>
</button>
</div>
</div>
<!-- ========================================================
         CSS
    ========================================================= -->
<style>

        /* =====================================================
           STICKY CTA
        ====================================================== */

        .codegnan-sticky-cta {

            position: fixed;

            left: 0;

            right: 0;

            bottom: 50px;

            z-index: 9999;

            width: 70%;

            margin: auto;

            padding: 14px 20px;

            background:

                radial-gradient(
                    circle at 10% 50%,
                    rgba(83, 91, 242, 0.22),
                    transparent 32%
                ),

                radial-gradient(
                    circle at 90% 50%,
                    rgba(124, 58, 237, 0.18),
                    transparent 32%
                ),

                linear-gradient(
                    135deg,
                    #111827 0%,
                    #172554 50%,
                    #111827 100%
                );

            border-top: 1px solid rgba(255, 255, 255, 0.12);

            box-shadow:
                0 -8px 35px rgba(0, 0, 0, 0.18);

            font-family: inherit;

            border-radius: 14px;

            animation: codegnanCtaSlideUp 0.45s ease-out;

        }



        /* =====================================================
           INNER
        ====================================================== */

        .codegnan-sticky-cta__inner {

            position: relative;

            max-width: 1280px;

            margin: 0 auto;

            display: flex;

            align-items: center;

            justify-content: space-between;

            gap: 30px;

            padding: 0 30px;

        }



        /* =====================================================
           CONTENT
        ====================================================== */

        .codegnan-sticky-cta__content {

            min-width: 0;

            flex: 1;

        }



        /* =====================================================
           BADGE
        ====================================================== */

        .codegnan-sticky-cta__badge {

            display: inline-flex;

            align-items: center;

            gap: 7px;

            margin-bottom: 4px;

            font-size: 11px;

            font-weight: 700;

            line-height: 1;

            letter-spacing: 0.08em;

            text-transform: uppercase;

            color: #a5b4fc;

        }



        .codegnan-sticky-cta__dot {

            width: 7px;

            height: 7px;

            border-radius: 50%;

            background: #60a5fa;

            box-shadow:
                0 0 0 4px rgba(96, 165, 250, 0.12);

        }



        /* =====================================================
           TITLE
        ====================================================== */

        .codegnan-sticky-cta__title {

            margin: 0 0 4px !important;

            padding: 0 !important;

            color: #ffffff !important;

            font-size: clamp(17px, 2vw, 23px) !important;

            line-height: 1.25 !important;

            font-weight: 700 !important;

        }



        /*
         * Mobile title hidden by default.
         */

        .codegnan-sticky-cta__title--mobile {

            display: none;

        }



        /* =====================================================
           DESCRIPTION
        ====================================================== */

        .codegnan-sticky-cta__description {

            margin: 0 !important;

            padding: 0 !important;

            max-width: 760px;

            color: rgba(255, 255, 255, 0.78) !important;

            font-size: 13px !important;

            line-height: 1.5 !important;

        }



        /* =====================================================
           BUTTONS
        ====================================================== */

        .codegnan-sticky-cta__actions {

            display: flex;

            align-items: center;

            gap: 10px;

            flex-shrink: 0;

        }



        .codegnan-sticky-cta__button {

            display: inline-flex !important;

            align-items: center;

            justify-content: center;

            gap: 8px;

            min-height: 44px;

            padding: 0 20px;

            border-radius: 8px;

            font-size: 13px !important;

            font-weight: 700 !important;

            line-height: 1 !important;

            text-decoration: none !important;

            transition:
                transform 0.2s ease,
                box-shadow 0.2s ease,
                background 0.2s ease;

        }



        /* =====================================================
           PRIMARY CTA
        ====================================================== */

        .codegnan-sticky-cta__button--primary {

            color: #ffffff !important;

            background: linear-gradient(
                135deg,
                #4f46e5,
                #7c3aed
            );

            box-shadow:
                0 5px 18px rgba(79, 70, 229, 0.35);

        }



        .codegnan-sticky-cta__button--primary:hover {

            color: #ffffff !important;

            transform: translateY(-2px);

            box-shadow:
                0 8px 24px rgba(79, 70, 229, 0.45);

        }



        /* =====================================================
           SECONDARY CTA
        ====================================================== */

        .codegnan-sticky-cta__button--secondary {

            color: #ffffff !important;

            background: rgba(255, 255, 255, 0.08);

            border: 1px solid rgba(255, 255, 255, 0.25);

        }



        .codegnan-sticky-cta__button--secondary:hover {

            color: #ffffff !important;

            background: rgba(255, 255, 255, 0.15);

            transform: translateY(-2px);

        }



        /* =====================================================
           CLOSE BUTTON
        ====================================================== */

        .codegnan-sticky-cta__close {

            position: absolute;

            top: -8px;

            right: -4px;

            width: 26px;

            height: 26px;

            display: flex;

            align-items: center;

            justify-content: center;

            padding: 0;

            border: 1px solid rgba(255, 255, 255, 0.18);

            border-radius: 50%;

            background: rgba(17, 24, 39, 0.95);

            color: rgba(255, 255, 255, 0.8);

            font-size: 18px;

            line-height: 1;

            cursor: pointer;

        }



        .codegnan-sticky-cta__close:hover {

            background: #ffffff;

            color: #111827;

        }



        /* =====================================================
           ANIMATION
        ====================================================== */

        @keyframes codegnanCtaSlideUp {

            from {

                transform: translateY(100%);

                opacity: 0;

            }

            to {

                transform: translateY(0);

                opacity: 1;

            }

        }



        /* =====================================================
           TABLET
        ====================================================== */

        @media (max-width: 900px) {

            .codegnan-sticky-cta__inner {

                gap: 18px;

                padding: 0 25px;

            }


            .codegnan-sticky-cta__description {

                display: none;

            }


            .codegnan-sticky-cta__button {

                padding: 0 15px;

            }

        }



        /* =====================================================
           MOBILE
        ====================================================== */

        @media (max-width: 600px) {

            .codegnan-sticky-cta {

                padding: 12px;

                padding-bottom:
                    calc(
                        12px + env(safe-area-inset-bottom)
                    );

                width: 90%;

                bottom: 85px;

            }


            .codegnan-sticky-cta__inner {

                display: block;

                padding: 0 10px;

            }


            .codegnan-sticky-cta__badge {

                display: none;

            }


            /*
             * Hide desktop title.
             */

            .codegnan-sticky-cta__title--desktop {

                display: none;

            }


            /*
             * Show mobile title.
             */

            .codegnan-sticky-cta__title--mobile {

                display: block;

            }


            .codegnan-sticky-cta__title {

                padding-right: 25px !important;

                margin-bottom: 8px !important;

                font-size: 16px !important;

            }


            .codegnan-sticky-cta__actions {

                display: grid;

                grid-template-columns: 1fr 1fr;

                width: 100%;

                margin-top: 10px;

            }


            /*
             * Blog has only one CTA.
             * Make it full width on mobile.
             */

            .codegnan-sticky-cta--blog
            .codegnan-sticky-cta__actions {

                grid-template-columns: 1fr;

            }


            .codegnan-sticky-cta__button {

                width: 100%;

                min-height: 42px;

                padding: 0 10px;

                font-size: 12px !important;

            }


            .codegnan-sticky-cta__close {

                top: -7px;

                right: -3px;

                width: 24px;

                height: 24px;

            }

        }



        /* =====================================================
           REDUCED MOTION
        ====================================================== */

        @media (prefers-reduced-motion: reduce) {

            .codegnan-sticky-cta {

                animation: none;

            }

        }

    </style>
<!-- ========================================================
         JAVASCRIPT
    ========================================================= -->
<script type="lazyJs">

        document.addEventListener(
            'DOMContentLoaded',
            function () {

                const cta =
                    document.getElementById(
                        'codegnan-sticky-cta'
                    );


                /*
                 * CTA doesn't exist.
                 */
                if (!cta) {
                    return;
                }


                /*
                 * =================================================
                 * CLOSE BUTTON
                 * =================================================
                 */

                const closeButton =
                    cta.querySelector(
                        '.codegnan-sticky-cta__close'
                    );


                if (closeButton) {

                    /*
                     * Don't show CTA again after the user
                     * closes it during the current browser session.
                     */

                    if (
                        sessionStorage.getItem(
                            'codegnan_sticky_cta_closed'
                        ) === '1'
                    ) {

                        cta.remove();

                        return;

                    }


                    closeButton.addEventListener(
                        'click',
                        function () {

                            cta.style.transform =
                                'translateY(100%)';

                            cta.style.opacity = '0';


                            setTimeout(
                                function () {

                                    cta.remove();

                                },
                                300
                            );


                            sessionStorage.setItem(
                                'codegnan_sticky_cta_closed',
                                '1'
                            );

                        }
                    );

                }


                /*
                 * =================================================
                 * TALK TO AN EXPERT
                 * =================================================
                 *
                 * Elementor Popup ID: 54143
                 *
                 * This ONLY applies to the website-wide CTA.
                 */

                const expertButton =
                    cta.querySelector(
                        '.codegnan-sticky-cta__button--expert'
                    );


                if (expertButton) {

                    expertButton.addEventListener(
                        'click',
                        function (e) {

                            e.preventDefault();


                            /*
                             * Elementor Pro popup
                             */

                            if (
                                typeof elementorProFrontend !== 'undefined' &&
                                elementorProFrontend.modules &&
                                elementorProFrontend.modules.popup
                            ) {

                                elementorProFrontend.modules.popup.showPopup(
                                    {
                                        id: 54143
                                    }
                                );

                            }

                        }
                    );

                }

            }
        );

    </script>
<script src="https://codegnan.com/wp-content/cache/w3-cache/js/205/wp-content/cache/w3-cache/js/custom_js_after_load.js" type="lazyJs"></script><script>(function () {
    function initFastMenu() {
        const menus = document.querySelectorAll(
            '.elementor-nav-menu--main .elementor-nav-menu'
        );

        menus.forEach(function (menu) {
            if (menu.dataset.fastMenuReady) return;
            menu.dataset.fastMenuReady = 'true';

            menu.addEventListener('pointerover', function (e) {
                if (!window.matchMedia('(min-width: 1025px)').matches) return;

                const item = e.target.closest('li.menu-item-has-children');
                if (!item || !menu.contains(item)) return;

                const link = item.querySelector(':scope > a');
                if (link) link.setAttribute('aria-expanded', 'true');
            });

            menu.addEventListener('pointerout', function (e) {
                if (!window.matchMedia('(min-width: 1025px)').matches) return;

                const item = e.target.closest('li.menu-item-has-children');
                if (!item || !menu.contains(item)) return;
                if (item.contains(e.relatedTarget)) return;

                const link = item.querySelector(':scope > a');
                if (link) link.setAttribute('aria-expanded', 'false');
            });
        });
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initFastMenu);
    } else {
        initFastMenu();
    }
})();
</script><script>const w3IsMobile=window.innerWidth<768?1:0,rootMargin="0px 0px "+w3LazyloadByPx+"px 0px",windowHeight=window.innerHeight;function w3EventsOnEndJs(){if(!document.getElementsByTagName("html")[0].classList.contains("jsload"))return void setTimeout(w3EventsOnEndJs,100);w3Bglazyload=0;w3LazyLoadResource([].slice.call(document.querySelectorAll("img[data-class='LazyLoad']")),"img"),setTimeout(function(){w3LazyLoadResource([].slice.call(document.querySelectorAll("div[data-BgLz='1'], section[data-BgLz='1']")),"bgImg")},1e3)}let w3LoadResource={},lazyObserver={};function w3LazyLoadResource(e,t){"IntersectionObserver"in window?(lazyObserver[t]=new IntersectionObserver(function(e,a){e.forEach(function(e){const a=document.body.getBoundingClientRect();(e.isIntersecting||(0!=a.top||-1!=window.w3Html.class.indexOf("w3_start"))&&e.boundingClientRect.top-windowHeight+a.top<w3LazyloadByPx)&&w3LoadResource[t](e.target)})},{rootMargin:rootMargin,scrollMargin:rootMargin,threshold:0}),setTimeout(()=>{e.forEach(function(e){"DIV"!=e.tagName&&"SECTION"!=e.tagName&&"IFRAMELAZY"!=e.tagName&&"IFRAME"!=e.tagName||1==e.getAttribute("data-BgLz")&&e.setAttribute("data-BgLz",2),lazyObserver[t].observe(e)})},10)):e.forEach(function(e){setTimeout(()=>{w3LoadResource["rl"+t](e)},10)})}function w3EventsOnStartJs(){convertToVideoTag(document.getElementsByTagName("videolazy")),loadVideos(),convertToIframes([].slice.call(document.querySelectorAll("iframelazy[data-class='LazyLoad']"))),setInterval(function(){startLazyLoad(),loadVideos()},1e3)}function loadVideos(){w3LazyLoadResource([].slice.call(document.querySelectorAll("video[data-class='LazyLoad'], audio[data-class='LazyLoad']")),"video")}function convertToIframes(e){e.forEach(function(e){var t,a=document.createElement("iframe");for(t=e.attributes.length-1;t>=0;--t)a.attributes.setNamedItem(e.attributes[t].cloneNode());a.src=e.dataset.src,e.parentNode.replaceChild(a,e),delete a.dataset.class}),w3LazyLoadResource(e=[].slice.call(document.querySelectorAll("iframe[data-class='LazyLoad']")),"iframe")}function startImgLazyLoad(){w3LazyLoadResource([].slice.call(document.querySelectorAll("img[data-class='LazyLoad'],img[src*='data:image/svg']")),"img"),w3LazyLoadResource([].slice.call(document.querySelectorAll("picture[data-class='LazyLoad']")),"picture")}function startLazyLoad(){startImgLazyLoad(),bgsLoad()}function bgsLoad(){w3LazyLoadResource(document.querySelectorAll("div[data-BgLz='1'], section[data-BgLz='1'], iframelazy[data-BgLz='1'], iframe[data-BgLz='1']"),"bgImg"),w3LoadResource.rlbgImg()}function lazyloadVideo(e){if(void 0===e.getElementsByTagName("source")[0])setTimeout(()=>{lazyloadVideoSource(e)},10);else for(var t=e.getElementsByTagName("source"),a=0;a<t.length;a++){var o=t[a];setTimeout(()=>{lazyloadVideoSource(o)},10)}}function lazyloadVideoSource(e){var t=e.getAttribute("data-src")?e.getAttribute("data-src"):e.src,a=e.getAttribute("data-srcset")?e.getAttribute("data-srcset"):"";null!=e.srcset&""!=e.srcset&&(e.srcset=a),void 0===e.getElementsByTagName("source")[0]?("SOURCE"==e.tagName?(e.src=t,e.parentNode.load(),null!==e.parentNode.getAttribute("autoplay")&&e.parentNode.play()):(e.src=t,e.load(),null!==e.getAttribute("autoplay")&&e.play()),"string"==typeof e.parentNode.src&&(e.parentNode.src=e.src)):e.parentNode.src=t,delete e.dataset.class}function convertToVideoTag(e){const t=e.length>0?e[0]:"";if(t){delete e[0];var a,o=document.createElement("video");for(a=t.attributes.length-1;a>=0;--a)o.attributes.setNamedItem(t.attributes[a].cloneNode());o.innerHTML=t.innerHTML,t.parentNode.replaceChild(o,t),"string"==typeof o.getAttribute("data-poster")&&o.setAttribute("poster",o.getAttribute("data-poster")),setTimeout(()=>{convertToVideoTag(e)},10)}}function loadAllLazyImages(){document.querySelectorAll('img[loading="lazy"]').forEach(e=>{e.dataset.src&&(e.src=e.dataset.src),e.loading="eager"})}w3LoadResource.rlvideo=function(e){lazyloadVideo(e),delete e.dataset.class},w3LoadResource.video=function(e){lazyloadVideo(e),delete e.dataset.class,lazyObserver.video.unobserve(e)},w3LoadResource.iframe=function(e){e.src=null!=e.dataset.src?e.dataset.src:e.src,delete e.dataset.class,lazyObserver.iframe.unobserve(e)},w3LoadResource.rliframe=function(e){e.src=e.dataset.src?e.dataset.src:e.src,delete e.dataset.class},w3LoadResource.bgImg=function(e){e.removeAttribute("data-BgLz"),lazyObserver.bgImg.unobserve(e)},w3LoadResource.rlbgImg=function(e){const t=document.getElementById("w3_bg_load");null!==t&&t.remove()},w3LoadResource.picture=function(e){const t=e.querySelectorAll("source");e.removeAttribute("data-class");const a=e.querySelector("img");t.forEach(e=>{e.setAttribute("fetchpriority","high"),e.dataset.srcset&&(e.srcset=e.dataset.srcset,e.removeAttribute("data-srcset"))}),w3LoadImg(a),lazyObserver.img.unobserve(e)},w3LoadImg=function(e){e.setAttribute("fetchpriority","high"),w3IsMobile&&e.getAttribute("data-mob-src")?e.src=e.getAttribute("data-mob-src"):e.src=e.dataset.src?e.dataset.src:e.src,e.dataset.srcset&&(e.srcset=e.dataset.srcset),e.removeAttribute("data-srcset"),e.removeAttribute("data-src")},w3LoadResource.img=function(e){w3LoadImg(e),lazyObserver.img.unobserve(e)},w3LoadResource.rlimg=function(e){e.src=e.dataset.src?e.dataset.src:e.src,e.srcset=e.dataset.srcset?e.dataset.srcset:e.srcset,delete e.dataset.class},setTimeout(()=>{startLazyLoad()},100),"function"==typeof w3BeforeLoad&&w3BeforeLoad(),window.addEventListener("beforeprint",()=>{loadAllLazyImages()});</script></body>
</html>
<!--Mobile Cache Created By Makfast Pro at 2026-12-19 10:30:59 UTC in 18.65 secs-->
<!-- Dynamic page generated in 18.786 seconds. -->
<!-- Cached page generated by WP-Super-Cache on 2026-12-19 10:30:59 -->
<!-- Compression = gzip -->
<!-- super cache -->

title = soup.title.text
print(title)
print(type(title))
     
Codegnan: Online & classroom IT training institute (India)
<class 'str'>

headings = soup.find('h1').text
headings
     
'Where Talent  Meets Opportunity '

headings = soup.find_all('h3')
for i in headings:
  print(i.text.strip())
     
4.5K+ Happy Students
Batch Starts
Limited Seats
Batch Starts
Limited Seats
Batch Starts
Limited Seats
Hands-On Learning
Communication skills
Mock interviews
Placement focused Training
One to one mentoring
Practice sessions
Customised LMS
React JS Interview Questions for Freshers (2027) with Coding Rounds
RAG Interview Questions and Answers: Freshers to 3 Years
Playwright Interview Questions for Freshers (2027): Answers with Code
How to Learn Python from Scratch: A Step-by-Step Beginner’s Guide
How to Start a Career in Software Testing (2026 Guide)
Can a Beginner Learn Python Full Stack in 6 Months?
Hackathon- Events- Communities - Workshops
Vijayawada
Hyderabad: JNTUH
Visakhapatnam
Our Courses in Vijayawada
Our Courses in  Hyderabad
Our Courses in Visakhapatnam
4384+
4.8 ★
