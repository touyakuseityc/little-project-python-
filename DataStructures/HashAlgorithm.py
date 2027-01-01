import hashlib as ha
text_1="HelloWorld"
text_2="helloworld"
result_1=ha.sha256(text_1.encode()).hexdigest()
result_2=ha.sha256(text_2.encode()).hexdigest()
print(result_1)
print(result_2)