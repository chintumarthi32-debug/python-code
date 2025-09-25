try:
    f = open("data.txt")
except exception as e:
    print("error:",e)
finally:
    print("file handling attempted")    
    