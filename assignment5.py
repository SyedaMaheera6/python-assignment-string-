print("\"PROFESSIONAL EMAIL MANAGEMENT SYSTEM")
email = "aqib .asifa@ softwarehouse.com" 
"""print emplyee username,company name,
domain extension and email without domain extension,
first 12 characters of email and last 10 characters of email"""
employee_username=email[0:10]
company_name=email[13:27]
domain_extension=email[27:]
email_without_domain_extension="(employee_username)+(company_name)"
first_12_char_of_email=email[0:13]
last_10_char_of_email=email[-10:]
print("employee username:",employee_username)
print("company name:",company_name)
print("domain extension:",domain_extension)
print("email without domain extension:",email_without_domain_extension)
print("first 12 characters:",first_12_char_of_email)
print("last characters:",last_10_char_of_email)
print(':::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::')
print("E-COMMERCE PRODUCT CODE ANALYZER")
print("::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
product_code = "MOB_APPLE-IPHONE15PRO-256GB-BLACK"
"""print product category,company name,model name,storage size,
product color,first character of company name last character of model name """
category=product_code[0:3]
company=product_code[4:9]
model=product_code[10:21]
storage = product_code[22:27]
color= product_code[28:]
first_char_company=product_code[4]
last_char_model=product_code[20]
print(" product category:",category)
print("company name:",company)
print("model name:",model)
print("storage size:",storage)
print("product color:",color)
print("first characters of company name:",first_char_company)
print("last character of model name:",last_char_model)
print(":::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
print("ONLINE BANKING SMS PROCESSOR")
print("::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
banking_sms= "PKR25000 amount has been succesfully transfer to account 45892"
"""print transferred amount only,account number only transaction status word only
first 25 characters, last 15 characters and count how many times letter"a" appears"""
transferred_amount=banking_sms[4:9]
account_num=banking_sms[-5:]
transaction_status=banking_sms[19:30]
first_25_characters=banking_sms[0:26]
last_15_charcters=banking_sms[-15:]
count_letter_a=banking_sms.count("a")
print("transerred amount:",transferred_amount)
print("account numbet:",account_num)
print("transaction status:",transaction_status)
print("first 25 characters:",first_25_characters)
print("last 15 characters:",last_15_charcters)
print("count letter a:",count_letter_a)
print("::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
print("UNIVERSITY STUDENT RECORD FORMATTER")
print(":::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
student_data="BSCS|2026|045|Muhammad Ali Khan"
"""print department name,batch year,roll number,
student full name, only first name,initials of student name"""
department_name=student_data[0:4]
batch_year=student_data[5:9]
roll_num=student_data[10:13]
student_full_name=student_data[14:]
first_name=student_data[14:22]
initials=student_data[14]+student_data[23]+student_data[27]
print("department name:",department_name)
print("batch year:",batch_year)
print("student full name:",student_full_name)
print("student first name:",first_name)
print("initials of student:",initials)
print("::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
print("WEBSITE URL PROCESSING SYSTEM")
print("::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
url="https://www.amazonshoppingstore.com"
""" remove "https://",remove"www.",
print website name only,print domain extension,
check whether URL ends with ".com",print middle portion of URLusing slicing """
no_https = url.replace("https://","")
no_www = url.replace("www.","")
website_name=url[12:31]
domain_extension=url[-4:]
whether_url_ends_with_com=url.endswith(".com")
middle_portion=url[8:8]
print("remove\"https://\"",no_https)
print("remove\"www.\"",no_www)
print("website name:",website_name)
print("domain extension:",domain_extension)
print("whether url endswith .com:",whether_url_ends_with_com)
print("middle portion:", middle_portion)
print(":::::::::::::::::::::::::::::::::::::::::::::::::::::::")
print("SECURE PASSWORD FORMATTER")
print(":::::::::::::::::::::::::::::::::::::::")
password="maheera.123"
"""print hidden password,print first character,print last character,
print total password length,print middle characters using slicing
,check whether password end with a specific number"""
hidden_password_format="*"*len(password)
first_character=[0]
last_character=[-1]
password_length =len(password)
middle_characters=password[2:2]
whether_password_endswith_num= password.endswith("4")
print("hidden password format:",hidden_password_format)
print("first character;",first_character)
print("last character:",last_character)
print("total password length:",password_length)
print("middle characters:",middle_characters)
print("whether password endswith number:",whether_password_endswith_num)
print(":::::::::::::::::::::::::::::::::::::")
print("FILE MANAGEMENT SYSTEM")
print(":::::::::::::::::::::::::::::::::::::::::::::::::::::::")
file_name="python_final_project_documention_2026.pdf"
""" replace underscores with spaces,print filename without extension,print extension only
check whether file is PDF,print20 charcters,print last 10 characters"""
replace_underscores=file_name.replace("_"," ")
file_name_without_extensions=file_name[0:-5]
extension=file_name[-4:]
whether_file_is_PDF=file_name .endswith("PDF")
first_20_characters=file_name[:21]
last_10_characters=file_name[-11:]
print(" under score replace by space:",replace_underscores)
print("file name without extension:",file_name_without_extensions)
print("extension:",extension)
print("whether file is pdf:",whether_file_is_PDF)
print("first 20 characters:",first_20_characters)
print("last_10_characters:",last_10_characters)
print("::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
print("SOCIAL MEDIA USER GENERATOR")
print(":::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::")
first_name="syeda"
last_name="maheera"
favourite_game ="free fire"
lucky_number="3"
user_name=first_name + "_" + last_name+ "_" + favourite_game+ "_" + lucky_number
"""print user name without lucky number,oly game name,only lucky number
first 8 characters,last 6 characters,username in capitalize format"""
user_name_without_lucky_number=user_name[0:-2]
game_only=favourite_game
lucky_number_only =lucky_number
first_8_charcters=user_name[0:11]
last_6_characters=user_name[-6:-1]
capitalize_format=user_name.capitalize()
print("username without lucky number:",user_name_without_lucky_number)
print("game only:",game_only)
print("lucky number only:",lucky_number_only)
print("first 8 characters:",first_8_charcters)
print("last 6 characters:",last_6_characters)
print("capitalize format:",capitalize_format)
