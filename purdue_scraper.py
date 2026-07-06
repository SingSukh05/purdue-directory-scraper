#goal is to collect publicly available contact information 



#libraries used
import requests #Fetch pages
from bs4 import BeautifulSoup #parse html
import csv #write data
import re #clean up names


BASE_URL = "https://engineering.purdue.edu/Engr/People/ptDirectory?letter="
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#loop through A to Z to get every directory page
#regex to split them 

# Open csv file
with open("purdue_directory.csv", "w", newline="", encoding="utf-8") as file:
   writer = csv.writer(file)
   writer.writerow(["First Name", "Last Name", "Position", "Department", "Campus", "Phone", "Email", "Profile URL"])


   #tracks URLs we've already processed
   seen_profiles = set()


#fetch the corresponding page and parse it."
   for letter in LETTERS:
       url = BASE_URL + letter
       response = requests.get(url, timeout=10)
      
       if response.status_code != 200:
           print(f"Failed to fetch {url}")
           continue
      
      # person's container by its HTML class.
       soup = BeautifulSoup(response.text, "html.parser")
      
      
       people = soup.find_all("div", class_="row")

#We pull out the full name and use regex to split it into first and last names.
             
       for person in people:
           try:
               name_tag = person.find("a", class_="emphasize")
               if not name_tag:
                   continue #if there is no name then skip it
              
               profile_url = name_tag["href"]


              #seen
               if profile_url in seen_profiles:
                   continue
               seen_profiles.add(profile_url)


               full_name = name_tag.get_text(strip=True)
              # print(f"Full Name: {full_name}") 
              
               #split the name if it's in one string "Abubakar Abba"
               name_parts = re.findall(r'[A-Z][^A-Z]*', full_name) 
              
               if len(name_parts) > 1:
                   first_name = name_parts[0]
                   last_name = " ".join(name_parts[1:])
               else:
                   first_name = full_name
                   last_name = "N/A" 


               position = person.find("div", class_="people-list-title").text.strip() if person.find("div", class_="people-list-title") else "N/A"
              
               #Get Departemnt
               department_divs = person.find("div", class_="col-12 col-sm-8 list-name").find_all("div")
               department = department_divs[1].text.strip() if len(department_divs) > 1 else "N/A"


               #Get Ca,mpus
               campus = department_divs[2].text.strip() if len(department_divs) > 2 else "N/A"


               #Get Phone NUM
               phone = person.find("div", class_="people-list-phone")
               phone = phone.text.strip() if phone else "N/A"  # If no phone number, return "N/A"


               #Get Email
               email = person.find("a", class_="people-list-email")["href"].replace("mailto:", "") if person.find("a", class_="people-list-email") else "N/A"

                #write to csv file
               writer.writerow([first_name, last_name, position, department, campus, phone, email, profile_url])


           except Exception as e:
               print(f"Error processing entry: {e}")
               continue 


print("Scraping completed. Data saved to purdue_directory.csv.")



#Asem Aboelzahab
#Lead Instructional Labs and Senior Design Projects Coordinator
#BME, ENE, EPICS
#West Lafayette
#(765) 494-0209
#aboelzahab@purdue.edu



