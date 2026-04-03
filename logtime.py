import time

def logtime(func):
	def wrap(*args, **kwargs):
		begin = time.perf_counter()
		print(f"begin time = {begin:.20f}")
		result = func(*args, **kwargs)
		end = time.perf_counter()
		print(f"end time = {end:.20f}")
		print(f"Exection time (end time - begin time) of {func} = {end - begin:.20f} sec")
		return result
	return wrap

@logtime
def test():
	total = 0
	for i in range(1_000_000):
		total += i
	return total

print (f"function test() returns = {test()}") 
