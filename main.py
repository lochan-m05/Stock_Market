import yfinance as yf

def Stock(name):
 
    St_name = yf.Ticker(name)
    
   
    print("-------------------")
    print(f"Data for: {name.upper()}")
    print("1. Historical Market Data")
    print("2. Options Data")
    print("3. Company Information")
    print("-------------------")
    
    
    choice = input("Enter your choice: ")
    
   
    if choice == "1":
        start_date = input("Enter the start date (YYYY-MM-DD): ")
        end_date = input("Enter the end date (YYYY-MM-DD): ")
        
        
        hist_specific = St_name.history(start=start_date, end=end_date)
        
        if hist_specific.empty:
            print(f"\nNo data found for {name.upper()} in the specified date range.")
        else:
            
            print(f"\n--- Historical Data for {name.upper()} ---")
            print(hist_specific.head())

   
    elif choice == "2":
        exp_dates = St_name.options
        if not exp_dates:
            print(f"\nNo options data found for {name.upper()}.")
            return
            
        print(f"\n--- Option Expiration Dates for {name.upper()} ---")
        print(exp_dates)
        
        
        option_chain = St_name.option_chain(exp_dates[0])
        
        print(f"\n--- Call Options (expiring {exp_dates[0]}) ---")
        print(option_chain.calls.head())
        
        print(f"\n--- Put Options (expiring {exp_dates[0]}) ---")
        print(option_chain.puts.head())

   
    elif choice == "3":
        company_info = St_name.info
        print("\n--- Company Information ---")
        print(f"Sector: {company_info.get('sector', 'N/A')}")
        print(f"Full-Time Employees: {company_info.get('fullTimeEmployees', 'N/A')}")
        print("\n--- Business Summary ---")
        print(company_info.get('longBusinessSummary', 'No summary available.'))
        
    
    else:
        print("Invalid choice. Please run the program again and select 1, 2, or 3.")



print("Wellcome to Stock Market!!")
Stname=input("Enter the Stock Name :")
Stock(Stname)
