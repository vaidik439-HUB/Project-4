import numpy as np
print("Welcome to the Data Analyzer and Functional Transformer Program.")

print("Main Menu:")
print("1. Input Data,\n2. Display Data Summary (Built-in Functions),\n3. Calculate Factorial(Recursion),\n4. Filter Data by Threshold,\n5. Sort Data,\n6. Display Data Statistics (Return Multiple Values),\n7. Exit")

while True:
    choice=int(input("Enter your choice (1-7): "))
    if choice==1:
        data=input("Enter data for a 1D array (separated by spaces):")
        data_list=list(map(int,data.split()))
        print("Data has been stored successfully!\n")

    elif choice==2:
        if 'data_list' in locals():
            print("Data Summary:")
            print(f"-Total elements:{len(data_list)}")
            print(f"-Minimum value:{min(data_list)}")
            print(f"-Maximum value:{max(data_list)}")
            print(f"-Sum of all values:{sum(data_list)}")
            print(f"-Average value:{round(np.mean(data_list),2)}\n")
        else:
            print("No data available. Please input data first.\n")

    elif choice==3:
        n=int(input("Enter a number to  calculate its factorial:"))
        def factorial(n):
            if n==0 or n==1:
                return 1
            else:
                return n*factorial(n-1)
        print(f"The factorial of {n} is: {factorial(n)}\n")

    elif choice==4:
        if 'data_list' in locals():
            threshold=float(input("Enter a threshold value to filter out data above this value:"))
            filtered_data=list(filter(lambda x:x>=threshold,data_list))
            print(f"Filtered Data (Values >= {threshold}): {filtered_data}\n")
        else:
            print("No data available. Please input data first.\n")  

    elif choice==5:
        if 'data_list' in locals():
            sort_order=int(input("Choose sorting order:\n1. Ascending\n2. Descending\nEnter your choice (1 or 2):"))
            sorted_data=sorted(data_list,reverse=(sort_order==2))
            print(f"Sorted Data ({'Descending' if sort_order==2 else 'Ascending'}): {sorted_data}\n")
        else:
            print("No data available. Please input data first.\n")

    elif choice==6:
        if 'data_list' in locals():
            def dataset_statistics(data):
                min_val=min(data)
                max_val=max(data)
                mean_val=round(np.mean(data),2)
                return min_val,max_val,mean_val
            min_value,max_value,mean_value=dataset_statistics(data_list)
            print(f"Dataset Statistics:\n-Minimum Value: {min_value}\n-Maximum Value: {max_value}\n-Mean Value: {mean_value}\n")
        else:
            print("No data available. Please input data first.\n")

    elif choice==7:
        print("Thank you for using the Data Analyzer and  Transformer Program. Goodbye!")
        break


    
                
                
        
    