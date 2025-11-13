#break used to stop a loop
#continue used to skip 


for i in range(1,11):

    #continue :skip 5 
    if i == 5:
        print("skipping")
        continue

    #break : stop completely at number 8
    if i == 8:
        print("loop finished")
        break

    print(i)


   