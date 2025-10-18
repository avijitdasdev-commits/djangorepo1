#program for Reading the data from csv file by using csv module in the form of dictionary--dictReader()
#CSVDictReadEx1.py
import csv
with open("D:\\EDITPLUS\\NOTES\\student.csv","r")as fp:
	#Special reder object created
	csvdr=csv.DictReader(fp)# here csvr is an object bof<class,'csv.DictReader'>
	
	for record in csvdr:#here record is an object of<class,Dict>
		print("-" * 50)
		for k,val in record.items():
			print("\t{}-------{}".format(k,val))
		print()
	print("-" * 50)
	# git Hub Modyfing
	# add new futures

	print("-" * 50)
	print("-" * 50)
	print("-" * 50)