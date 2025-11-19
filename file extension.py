filename=input("enter the file name:")
parts=filename.split(".")
if len(parts)>1:
    print("the file extension is:",parts[-1])
else:
 print("the file has no extension" )
