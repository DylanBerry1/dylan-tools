class DylanMatrix:
	'''
	will only accept 2d matrices
	'''
	
	def __init__(self, matrix):
		'''
		just run through and check if it is a list of lists, accept if so and raise error if not
		also check if the lists are the same size
		>>> isinstance(DylanMatrix([[2, 3, 4], [1, 2, 3], [6, 2, 3]]), DylanMatrix)
		True
		
		>>> DylanMatrix([[2, 3, 4], 5, [6, 2, 3]])
		Traceback (most recent call last):
		...
		AssertionError
		
		>>> DylanMatrix([[2, 3, 4], ['a','a','a'], [6, 2, 3]])
		Traceback (most recent call last):
		...
		AssertionError
		
		>>> DylanMatrix([[2, 3, 4], [5], [6, 2, 3]])
		Traceback (most recent call last):
		...
		AssertionError
		
		>>> proper_call = DylanMatrix([[2, 3, 4], [1, 2, 3], [6, 2, 3]])
		>>> proper_call.shape
		(3, 3)
		'''
		assert isinstance(matrix, list)
		assert all([isinstance(col, list) for col in matrix])
		assert all([isinstance(value, int)  for col in matrix for value in col])
		assert all([len(matrix[i]) == len(matrix[i + 1]) for i in range(len(matrix) - 1)])
		
		self.matrix = matrix
		
		x = len(matrix)
		y = len(matrix[0])
		
		self.shape = (x, y)
		
		
		
	def __repr__(self):
		'''
		>>> DylanMatrix([[1,2,3]])
		[[1, 2, 3]]
		'''
		return f"{self.matrix}"
	
	def __mul__(self, other):
		'''
		2 cases, one for an int, where it scales, and one for another matrix
		O(n^2 * d) if multiplying matrices, O(n*d) for scaling where n and d are dimensions of the matrix
		>>> tester = DylanMatrix([[1, 2, 3], [4, 5, 6]])
		>>> tester * 2
		[[2, 4, 6], [8, 10, 12]]
		
		>>> tester2 = DylanMatrix([[1, 2], [2, 3], [3, 4]])
		>>> tester * tester2
		[[14, 20], [32, 47]]
		
		>>> tester3 = DylanMatrix([[1]])
		>>> tester * tester3
		Traceback (most recent call last):
		...
		AssertionError
		
		>>> tester4 = DylanMatrix([[1, 2, 3, 4, 5], [2, 3, 4, 5, 6]])
		>>> tester2 * tester4
		[[5, 8, 11, 14, 17], [8, 13, 18, 23, 28], [11, 18, 25, 32, 39]]
		'''
		assert isinstance(other, int) or isinstance(other, DylanMatrix) #checks to see if passed object is int(scale) or matrix(multiply)
		if isinstance(other, int):
			#scale da matrix
			return DylanMatrix([[x * other for x in col] for col in self.matrix]) #might be a performance killer on large matrices due to the checks ran when a new matrix is created
		else:
			assert self.shape[1] == other.shape[0] #checks matrices to see if valid for matrix multiplication
			
			#create space to hold new multiplied matrix
			final_matrix = []
			for k in range(self.shape[0]):
				#create new row in final matrix
				final_matrix.append([])
				for i in range(other.shape[1]):
					#reset total to do the addition for matrix multiplication
					total = 0
					for j in range(other.shape[0]):
						total += self.matrix[k][j] * other.matrix[j][i]
					
					#tacks on total to end of current row for matrix
					final_matrix[k].append(total)
			return DylanMatrix(final_matrix)
		
		
		return
	
	def __add__(self, other):
		return
		
	def __sub__(self, other):
		return
	
	