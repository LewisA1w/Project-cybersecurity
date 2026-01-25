```figlet
      ╺┳╸╻ ╻┏━╸   ┏━┓╻ ╻╺┳╸┏━┓┏━╸╻╻  ╻  ┏━╸┏━┓   ┏━╸┏━┓┏━┓╺┳╸╻ ╻┏━┓┏━╸┏━┓
       ┃ ┣━┫┣╸ ╺━╸┣━┫┃ ┃ ┃ ┃ ┃┣╸ ┃┃  ┃  ┣╸ ┣┳┛╺━╸┃  ┣━┫┣━┛ ┃ ┃ ┃┣┳┛┣╸ ┣┳┛
       ╹ ╹ ╹┗━╸   ╹ ╹┗━┛ ╹ ┗━┛╹  ╹┗━╸┗━╸┗━╸╹┗╸   ┗━╸╹ ╹╹   ╹ ┗━┛╹┗╸┗━╸╹┗╸
                           ``` 
One day,  I am thinking about what type of details that can a website take by just visiting that website. so, I get know about the autofiller-capturerer 

### **What is Autofill in website ?**
When you visit a website and there is some input forms to fill any type of data like email, password, time, State, District, Pin-code, etc. 

- when you fill this data **Google-keyboard** or **any-mboile-keyboard** saves this data in the browser by which, If you again visit some sites and same data you want to fill then, the google suggests you to fill the data that I saved in the browser and you press this button to fill. As shown in this image:- 

![Autofiller](image2.png "Auto-fill-suggested-by-google_or_browser")

> I think you got the basic-idea of autofill in website, Let's talk about the offensive use of autofill

so, as a **Cracker** you can use autofiller to capture  all the data like ___email, Address, State, Phone-number, Pin-code, Country, Name___ from the Victim. Before moving on How to capture the data from the vicitm. I would like to explain the **theory** or **Idea** behind the ***autofill-caputrer-working***

### **THEORY BEHIND THE AUTOFILL CAPTURER**

 1. That HTML does NOT hack the browser.
 2. Instead, it tricks the browser’s autofill system by:- 
    - Creating invisible input fields (ghost fields)
    - Giving them standard autofill keywords (autocomplete="email", tel, etc.)
    - Letting the browser autofill them automatically
    - Using JavaScript to copy those values into hidden fields
    - Saving the data to a file when the form is submitted
 3. So the browser voluntarily fills the data — the page just listens. 
 4. NOTE:- The autofiller only work if the browser have save auto-fills. 


### **Live working of Auto-filler** 

1. Download this [HTML_File](Autofill_capturer_of_browser.html)
2. Open in the browser
3. You can see a input-field
4. Click on that **"Broswer will recomended to fill the input-field"** using the autofill
5. Victim will think he only enters the name using the autofill. But, no:- 
   - Victim entered all the data that present in the Browser's Autofill. 
6. Your all the input data get saved on a file named as [user_data.txt](user_data.txt) which contains following data, as shown in the image:-   



![image](image.png)
