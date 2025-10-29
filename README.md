# General-Election-2024

## Tabel of contents

1. [Indroduction](#Indroduction)
2. [Requirements](#requirements)
3. [Why I Went with a GUI instead of a CLI](#why-i-went-with-a-gui-instead-of-a-cli)
4. [Use cases](#use-cases)
5. [Class diagrams](#class-diagrams)
6. [Wireframe](#wireframe)
7. [How the project will be managed](#how-the-project-will-be-mangaed)
8. [Test table](#test-table)
9. [Conclushion](#conclushion)
10. [How to use the code](#how-to-use-the-code)
11. [Refrences](#refrences)

## Indroduction

In this project, the goal of the program is for the user to find out about all of the different election results from the UK general election in 2024, which will be displayed in a way that the user can easily understand the data. The program will use a GUI (graphical user interface) so the user can easily navigate the program and get the data they want. In addition to this, the program will be an executable file so it can easily be run by the user offline as well as this, the user would not need to have Python installed to execute the program. 

## Requirements 

The requirements of this program include making sure that the program .exe can run on other machines without the custom libraries installed. Next, make sure that the interface can easily be understood and navigated through by the user. As well as making sure that all of the fonts are readable for the user, making sure that when the data is outputted by the GUI, it would be in a digestible format for the user. In addition to that, making sure that the contrast and the colours make the content of the GUI easy to read. Moreover, making sure that the user can get different information, such as the number of votes in a Constituency, the number of votes per party, which party won, which candidate is representing the party, if the winning party has a majority and by how much, which country that election took place in (out of England, Scotland, Wales and northern island) and what Constituency name is.

## Why I Went with a GUI instead of a CLI

I went with a GUI (graphical user interface) instead of a CLI (command line interface) because GUIs are easier to use for users than CLIs, and some users may feel that using a CLI is daunting and more intimidating than a GUI. Secondly, users can get to grips with a GUI quicker than they can with a CLI. Third is that a GUI is a lot more customisable than a CLI, so the user experience can be more tailored as well, and it will allow your program to stand out from the others (because people can remember images more than words). In addition, having a GUI can keep a user more engaged because of the extra colour that a GUI can bring. Finally, Another benefit of using a GUI over a CLI is that less user input validation would be needed because, with a GUI, the user just needs to press a button, and the program would only need to run certain bits of code based on that button press. However, with a CLI you would have to validate all of the inputs of the user going between menus. 

## Use cases

Use case 1:

1.	When the program is running, the window is opened.
2.	After this, the hamburger menu, home menu label and text label will be displayed.

Use case 2:

1. when the hamburger menu is pressed the navigation side bar appers.
2. the home menu button appers.
3. the election data menu button appers.
4. the setting menu button appers.

use case 3:

1. when the the user is in the hamburger menu
2. when pressed the election data button will take the user to the election data menu
3. The election data menu will have all of its widgets such as the drop down boxes, text boxes and labels 
4. All of the widgets from the home menu will be gotton rid off as well as the settings menu
5. In the hamburger menu when pressed the settings button will take the user to the settings menu
6. which will then display all of the settings widgets
7. then when the home button is pressed within the hamburger menu it will bring the user to the home menu
8. which will get rid of the settings menu and election data menus frames

use case 4:

1. when the user goes on the settings menu
2. the user will see a drop down box when pressed 
3. will show the user 3 options system, dark and light
4. when the option "system" is pressed the program will set the current theme to system
5. when the option "dark" is pressed the program will set the current theme to dark
6. when the option "light" is pressed the program will set the current theme to light

use case 5:

1. The user can select a party 
2. the user can then press the search file button
3. all of the filds with the selected party where they won will be displayed on the election data menu
4. the user can select a constituency type
5. the user can press the search file button
6. all of the related fields with the selected constituency will be shown on the election data menu
7. the user can select a country 
8. the user can then press the search file button
9. all of the related fields with the selected country will be shown on the election data menu
10. the user can select a regon
11. the user can then press the search file button
12. all of the related fields with the selected regon will be shown on the election data menu
13. the user should be able to select up to 3 filters
14. then press the search file button
15. then all of the related fileds should be displayed
16. if there is no data based on the filters selected there will be an error message displayed notifying the user

use case 6:

1. the show Constituency button should be displayed on the election data menu
2. when the button is pressed by the user all of the Constituencys will be displayed
3. the show MPS button should be displayed 
4. when the show MPS button is pressed all the MPS will be displayed
5. the constiuncancy search button should be displayed 
6. when presssed it should diplay the infomation about the Constituency that was searched and then should display a pie chart of where all of the votes went whithin that Constituency
7. the show votes button should be displayed 
8. when pressed it should show the user a pie chart of the ammount of votes that where cast and which ones where ellagable and which ones where not

use case 7:

1. when the close button is pressed
2. the user will be presented with a window asking if they want to close or not

## Class diagram

![alt text](/images%20for%20readme%20file/class_diagram.png)

## Wireframe

![alt text](/images%20for%20readme%20file/image_for_home_menu_wireframe.png)

This above is the home menu with a label which will say home menu, so users can easily identify what menu they are on. Then, to the left of that, there is a hamburger menu button. When pressed, it will bring up the navigation menu (this button name will be replaced with an icon). After this, the icon will turn into an X to show that the hamburger menu can be closed. Finally, below the home menu label, there will be a short description of how to use the program. 

![alt text](/images%20for%20readme%20file/image_for_home_menu_with_hamburger_menu_open_wireframe.png)

This above is the home menu when the hamburger menu button is pressed. Where there is a hamburger menu button, when pressed, it would close this menu. Below that, there is a home button, which, when pressed, will bring the user to the home menu. Below that, there is an election data button, which, when pressed, will bring the user to the election data menu. Finally, below that, there is a settings menu, which, when pressed, will bring the user to the settings menu. 

![alt text](/images%20for%20readme%20file/image_for_election_data_menu_wireframe.png)

This is the election data menu where you can see the label with the election data menu so the user knows what menu there on. To the right of that is the hamburger menu button; when pressed, it will bring up the navigation sidebar, and the hamburger menu icon will turn to an X and back to the hamburger menu icon when pressed again. Below the election data menu label, there will be a frame with all of the data from the filters when the search button is pressed. Below the hamburger button, there is a filter label. Below that and to the left, you have the party’s label; below that, you have the drop-down select, allowing the user to select to filter by a certain party. To the right of that you have the drop down to select which type of constituency. Below that region drop-down where the user can filter by region. To the left of that, there is the country select where the country can be selected. Below that there is a search box so the user can search for a specific Constituency. Finally, there is the search button, which, when pressed, will search the file based on the user has selected filters.

![alt text](/images%20for%20readme%20file/image_for_election_data_menu_with_hamburger_menu_open_wireframe.png)

This is the election data menu with the hamburger menu open. The navigation sidebar will close if the hamburger menu button is pressed again. Below the hamburger menu button, there will be the home menu button. When pressed, it will bring the user to the home menu. Below that, there is the election data menu. When pressed, it will bring the user to the election data menu again. Finally, below that, there is the settings menu button, when pressed, which will bring the user to the settings menu.

![alt text](/images%20for%20readme%20file/image_for_settings_menu_wireframe.png)

In the settings menu at the top, there is a label with the settings menu so the user knows what menu they are on. To the left of that, there is the hamburger menu. When pressed, it will bring up the navigation sidebar and turn into an X, signing to the user that it can be closed. Below the hamburger menu button, there is a label and drop-down box that will allow the user to select whether they want dark or light mode. Then, finally, in the bottom right, there is the save setting button, which will save the settings and apply them. 

![alt text](/images%20for%20readme%20file/image_for_settings_menu_with_hamburger_menu_open_wireframe.png)

Finally, there is the settings menu with the navigation sidebar open. Which has the hamburger menu button, which, when pressed, will close the hamburger menu and turn the icon back into a hamburger from an X. Below that, there is the home menu button. When pressed, it will bring the user to the home menu. Below that, there is the election data menu. When pressed, it will bring the user to the election data menu. Finally, below that, there is the settings menu button, which will bring the user to the settings menu again.

## How the project will be mangaed

![alt text](/images%20for%20readme%20file/image_for_how_project_will_be_managed_p1.png)

![alt text](/images%20for%20readme%20file/image_for_how_project_will_be_managed_p2.png)

The project will be managed by using a gnat chart in notion where I will evaluate the progress of the project every week. Saying what has been done, what hasn't been done and why. Based on that I can make some changes to the gnat chart to make sure that the project stays on track. The project will be split into 3 phases: phase 1 being the planning phase, phase 2 being the development phase. Finally, phase 3, which is the closing phase. In phase 1, the introduction, requirements, wireframe, as well as the user story will be done. Then, in phase 2, the menus will be created, functionality will be added to the election data menu and settings menu. Finally, in phase 3, the weeks 1,2,3 as well as 4 evaluations, the conclusion and how the code works will be done.

### week 1 evaluation

![alt text](/images%20for%20readme%20file/image_for_week_1_evaluation.png)

Week 1 went well because I completed everything I scheduled, including the requirements, introduction, use cases, and menu creation. Based on this, I won't be making any changes to the schedule. 

This is how the program is looking so far:

![alt text](/images%20for%20readme%20file/image_for_week_1_code_home_menu.png)

This is the home menu, which has a label on the top saying home menu and below that there is another label with text in. Currently, the red backgrounds, the text and the layout are temporary while I add extra functionality to the program. So they may change as the development of the program continues. In addition to that the reason everything is red is so I can see the sizes of all of the different labels. 

![alt text](/images%20for%20readme%20file/image_for_week_1_code_hamburger_menu.png)

The hamburger menu above is displayed when the user presses the hamburger button and then hidden again when the button is pressed again. There are 3 buttons: the home button will take the user to the home menu, the election data button will take the user to the election data menu, and the settings button will take the user to the settings menu. As well as this eventually I would want to replace the text hamburger menu with a hamburger icon. 

![alt text](/images%20for%20readme%20file/image_for_week_1_code_election_data_menu.png)

Above is the election data menu, which, as you can see at the top, there is the label which has the name of the menu. Then below that, there are the filters with their own labels and drop-down menus where the user can select different filters. Below that, there is the search button, which the user will eventually use to display all of what they have filtered. To the right of the filters, there is a frame which will display the different rows based on their filters. 

![alt text](/images%20for%20readme%20file/image_for_week_1_code_settings_menu.png)

Finally, there is the settings menu, which has the settings label below that there is the setting to change the theme of the program. So when finished, the user will be able to change the theme from 3 options: dark mode, light mode and the theme of the system.

### week 2 evaluation 

![alt text](/images%20for%20readme%20file/image_for_week_2_evaluation.png)

Overall, this week has not gone according to plan because I have not implemented all the functionality I wanted within the election data menu. This is because I underestimated the difficulty of having multiple filters interact with one another. So, I will change my timeline to reflect this, but other than that, I still think that I can finish the project on time with this unfortunate delay (The changed gnat above). However, despite this, I have managed to add the functionality to the settings menu early.

![alt text](/images%20for%20readme%20file/image_for_week_2_code_election_data_menu.png)

The rest of the GUI is the same; other than that, you can now filter by party, and data will be shown in the table below. I decided to change where this data was being displayed from the side to the bottom because it would allow the user to have more horizontal space to see the data. The layout of the buttons will change because of this change.

### week 3 evaluation 

![alt text](/images%20for%20readme%20file/image_for_week_3_evaluation.png)

This week has gone significantly better than last week because I have now completed all of my code. Adding all of the required features to the election data menu. I also made some other changes to the colours and layout of my GUI. Now, I can confidently say that I can complete the project before the deadline.

![alt text](/images%20for%20readme%20file/image_for_week_3_code_home_menu.png)

In the above home menu, I have changed the colours of the background of all of my widgets to hex = #8A063C. 

![alt text](/images%20for%20readme%20file/image_for_week_3_code_hamburger_menu.png)

In the hamburger menu, I have changed the hamburger menu text with a hamburger menu icon. I have changed all of the backgrounds of the button to hex = #8A063C. Finally, I changed the hover effect to hex = #65042B.

![alt text](/images%20for%20readme%20file/image_for_week_3_code_election_data_menu.png)

On the election data menu, I have changed the colour of all of the widgets to hex = #8A063C and the button hover effects to hex = #65042B. I have also changed the layout of this menu having all of the filters on the left with its search and on the right having the constituency search when pressed will show the constituency in the table below and will show a pie chart in a separate window (like the image below).

![alt text](/images%20for%20readme%20file/image_for_week_3_code_election_data_menu_p2.png)

Below the constituency search, I have added a show MPS button, which will show all of the MPS and their names in the table below. To the right of that, I have the show constituency button, which shows all of the constituency names. Moreover, the user can also save the tables displayed into CSVs and then open them again using the function bar to the right of the display table. In addition to this, I have added a total number of seats widget, which can show the number of seats shown within the table based on the filters. Finally, below that, there is the display number of votes button, which shows the proportion of people who voted compared to the proportion of people who could have voted in a pie chart (like in the image below).

![alt text](/images%20for%20readme%20file/image_for_week_3_code_election_data_menu_p3.png)

![alt text](/images%20for%20readme%20file/image_for_week_3_code_settings_menu.png)

Finally, the settings menu colours have been changed to hex = #8A063C and the hover colour has been changed to hex = #65042B.

### week 4 evaluation

![alt text](/images%20for%20readme%20file/image_for_week_4_evaluation.png)

This week, I completed the project because I have now finished the testing and conclusion of the project before the due date, so all I need to do now is to hand it in, and the project will be fully completed.

## Test table

| Test number | Expected result | What happeded | Did it pass (y/n) |
|:------------|:-------------   |:------------- |:----------------- |
|01| When the program is ran the home menu is showed | when the program is ran the home menu is displayed | Y |
|02| Are all of the widegts displayed on the home menu | All widegets get displayed on the home menu as expected | Y |
|03| When the close button is pressed a window asking the user if they want to close should be displayed | When the close button is preesed a window douse get displayed asking the user if they want to close and when yes is pressed then the window is clossed but if no is pressed then the user is allowed to go back to the program | Y |
|04| When the hamburger button is pressed the hamburger navigation menu should be displayed | when the hamburger menu button is pressed the hamburger navigation menu is opened | Y |
|05| When the election data menu button is pressed from the hamburger navigation menu it should take the user to the election data menu and the hamburger navigation menu should get clsoed when the menu is opened | when the election data menu is pressed it brings the user to the election data menu and the hamburher navigation menu is closed | Y |
|06| When the election data menu is opened all of the widgets should be displayed correctly | all widgets are displayed correctly on the election data menu | Y |
|07| when in the hamburger menu when pressed the setting menu button is pressed it should bring the user to the settings menu | When pressed the settings menu button brings the user to the settings menu | Y |
|08| When the settings menu is opened all of the widgets are displayed correctly | all of the widgets are displayed correctly | Y |
|09| When the Home menu button is pressed from the hamburger navigation menu it should open the home menu | It takes the user back to the home menu | Y |
|10| When inputted with the test data "Rushcliffe" and then the constituency search button is pressed the program should display the row whith the constiuancy and the pie chart with the percentages of all of the diffrent parties that ran | this worked as intended becouse the correct row was displayed an the pie chart was shown | Y |
|11| when filtering the parties, constiuancy type and country a table should be shown which should be filtered by thoughs filters (test data = parties = "labour", constiuancy type = "county" and country = "England") | when the search button was pressed the table was shown with thoughs filters | Y |
|12| when filtering the parties, constiuancy type and regon a table should be shown which should be filtered by thoughs filters (test data = parties = "labour", constiuancy type = "county" and regon = "East midlands") | when the search button was pressed the table was shown with thoughs filters | Y |
|13| when useing 2 filters parties and constiancy type a table should be displayed with thoughs filters (test data = parties = "labour", consitancy type = "county") | when the search button was pressed the table was displayed with the filters selected | Y |
|14| when useing 2 filters parties and country a table should be displayed with thoughs filters (test data = parties = "labour", country = "England") | when the search button was pressed the table was displayed with the filters selected | Y |
|15| when useing 2 filters parties and regon a table should be displayed with thoughs filters (test data = parties = "labour", regon = "East midlands") | when the search button was pressed the table was displayed with the filters selected | Y |
|16| when useing 2 filters contiuancy type and country a table should be displayed with thoughs filters (test data = constiuancy type = "county", country = "England") | when the search button was pressed the table was displayed with the filters selected | Y |
|17| when useing 2 filters contiuancy type and regon a table should be displayed with thoughs filters (test data = constiuancy type = "county", regon = "East mindlands") | when the search button was pressed the table was displayed with the filters selected | Y |
|18| when useing 1 filter parties a table should be displayed with that filter (test data = "Reform Uk") | when the search button is pressed it displays a table with the filters selected | Y |
|19| when useing 1 filter constiuancy type a table should be displayed with that filter (test data = "County") | when the search button is pressed it displays a table with the filters selected | Y |
|20| when useing 1 filter country a table should be displayed with that filter (test data = "England") | when the search button is pressed it displays a table with the filters selected | Y |
|21| when useing 1 filter regon a table should be displayed with that filter (test data = "East midlands") | when the search button is pressed it displays a table with the filters selected | Y |
|22| When the theme is set to system the theme should be set to whatever the theme is set to on the system | this works as inteded becouse the machine is set to light mode and I went from dark mode to system and it set the theme to light | Y |
|23| when the theme is changed to light the theme should change to light | this works as intended setting the theme to light mode | Y |
|24| when the theme is changed to dark the theme should change to dark | this works as intended setting the theme to dark mode | Y |
|25| when the save button is pressed on the table side bar it should give the user the option to save | when pressed it allowed the user to save the table as a CSV file | Y |
|26| when the import CSV button is pressed it should open the previous table that was saved | it worked when the import CSV button was pressed I was able to select a CSV file from the directory then open it and then it displayed correctly | Y |

## Conclushion

Overall, my project went well because I completed the program before the deadline and met all of the requirements. All of my tests passed, the .exe runs on university machines without the required libraries installed, and I finished most of what I planned on time within the gnat chart. In addition to this, I added more features to the GUI than I planned, like the election data menu and adding more filters. I also adapted well through the development of the code because there were multiple times that I had to change the design of the program to add more of the features or it just made sense to move certain UI elements, like where the filter data table is displayed on the bottom so there is more horizontal space to view the table. As well as this, I was able to change my gnat chart midway through the project to adjust timelines because certain parts of the project were taking longer than expected. Moreover, the way I designed my code was good because the class system opened a menu and opened a new instance of that menu class, so if there were any issues on that menu, the user would only need to re-open the menu to fix the problem. It's also good that the program can handle up to 3 filters from the user so they can get the most specific information about a party's performance in different areas.

However, there were some issues, such as the fact that I should have managed the project better because I should have better predicted how much time adding features should have taken. Moreover, I didn’t do all of my planning documentation and case diagrams before I started the development of the code. This was because it took me longer than expected to do, so it ran over. As well as this, weekly evaluations were often done late because I focused on other tasks that I set for the rest of the day and often missed them. 

To prevent some of these issues in the future, I should have added some contingency time to my project and increased my time predictions. I should also have given myself more time to plan my project and for the weekly evaluations.

I also had some issues with my code, like there is no way to filter by an independent party, so users won't be able to find independents. In addition to this, if the user searches by the constituency which an independent party won, it won't get the correct statistics because the program doesn’t search for independents.  As well as this, the settings menu is quite lacklustre, only having 1 setting to change the theme of the application. Another issue is that the user cannot resize the window, which means that for devices with smaller screen sizes, it may be difficult for the user to use the program. Also, where the data gets displayed in the table, its colour doesn’t match the rest of the GUI if it's in dark mode and doesn’t match the theme in general. The final issue is that the pie charts are opened in a separate window instead of being a part of where the data is being displayed, which may be confusing for some users. Also, if the user doesn’t close the pie chart before pressing the display number of votes button, the pie charts will overlap, but it could still be fixed if the user closes the pie chart.

If I had more time I would have spent more time understanding how the CSV file was formatted so I could have figured it out. As well as this, I would have added some more settings to the settings menu, such as a scale option to change the scale of all of the buttons and a font option so users can select what font they want from a range of options. Moreover, I could have added some more filters which could have filtered how many seats a party gained compared to the last election. And my code could have been developed better if I understood classes more and how to implement them into my code. Finally, I would have implemented the hamburher menu turning into an X when pressed and back to the hamburger menu icon again when pressed.


## How to use the code

### How to run

To use the code, you can download the election results folder from the git hub repository, then run the .exe within that, and the program should work as intended. If you want to run the code, you will have to have Python installed and import multiple libraries, including customtkinter, pandas, pandas table, matplotlib and pil. To install Python libraries, you can open the command prompt and then use the command pip install (whichever library you want to install). Then that should work like the example below of customtkinter being installed.

![alt text](/images%20for%20readme%20file/image_for_pip_example.png)

In this case, It says that It's unwritable, but this is because I already have customtkinter installed.

### How to use the program as intended

To use this program, go to the election menu and there you will find filters that you can use to find specific information about how different parties did in the election and more. When using the filters you can use just 1 or up to 3 different filters. Note that you can not use the region and country filter at the same time because this can cause errors. In addition to this, when using the filters, there sometimes may be no result because, for example, if you filter how the SNP did in England, there won't be any results because they don't run in England.
As well as this when useing filters use the drop down menu and dont type into them becosue this may cause errors.

In the constituency search box, make sure that you have spelt the constituency correctly with the required capitals; otherwise, it will throw an error (to check how constituency are spelled you can press the show constituencies button which will show the correct spelling).

In addition, when doing the constituency search or the display votes, make sure that you close the pie chart before using any other filters because this can cause errors. Finally, if you encounter any issues with the election data menu, open another menu, go back to it, and try again because this can also fix issues (if any arise).

You can also save your table results to a CSV and then load them again within the table view by pressing the save button below.

![alt text](/images%20for%20readme%20file/image_for_csv_save.png)

And then load them again with the button below.

![alt text](/images%20for%20readme%20file/image_for_open_csv.png)

## Refrences

The refrences will take you to all of the diffrent websites and videos that helped me with the development of this code.

1. hamburger icon image: <a href="https://www.flaticon.com/free-icons/hamburger" title="hamburger icons">Hamburger icons created by Maan Icons - Flaticon</a>
2. Anon, 2021. Markdown [online]. Codecademy. Available at: https://www.codecademy.com/resources/docs/markdown/tables [Accessed 3 December 2024].
3. Anon, Auto-py-to-exe [online]. PyPI. Available at: https://pypi.org/project/auto-py-to-exe/ [Accessed 3 December 2024].
4. Bobbitt, Z., 2021. How to change the position of a legend in Matplotlib [online]. Statology. Available at: https://www.statology.org/matplotlib-legend-position/ [Accessed 9 November 2024].
5. Anon, How to remove 0% from pie chart [online]. Stack Overflow. Available at: https://stackoverflow.com/questions/50449628/how-to-remove-0-from-pie-chart [Accessed 9 November 2024].
6. Anon, Custom tkinter images [online]. Stack Overflow. Available at: https://stackoverflow.com/questions/70614251/custom-tkinter-images [Accessed 9 November 2024].
7. Anon, Matplotlib pie charts [online]. W3schools.com. Available at: https://www.w3schools.com/python/matplotlib_pie_charts.asp [Accessed 9 November 2024].
8. Anon, How do I add together integers in a list (sum a list of numbers) in python? [online]. Stack Overflow. Available at: https://stackoverflow.com/questions/13909052/how-do-i-add-together-integers-in-a-list-sum-a-list-of-numbers-in-python [Accessed 9 November 2024].
9. Anon, Pandas.DataFrame.to_string — pandas 2.2.3 documentation [online]. Pydata.org. Available at: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_string.html [Accessed 9 November 2024].
10. Anon, Python string strip() method [online]. W3schools.com. Available at: https://www.w3schools.com/python/ref_string_strip.asp [Accessed 9 November 2024].
11. Anon, Python string split() method [online]. W3schools.com. Available at: https://www.w3schools.com/python/ref_string_split.asp [Accessed 9 November 2024].
12. Sharma, D.P., How to get the input from the Tkinter Text Widget? [online]. Tutorialspoint.com. Available at: https://www.tutorialspoint.com/how-to-get-the-input-from-the-tkinter-text-widget [Accessed 16 November 2024].
13. Anon, Pandas.DataFrame.empty — pandas 0.18.1 documentation [online]. Pydata.org. Available at: https://pandas.pydata.org/pandas-docs/version/0.18/generated/pandas.DataFrame.empty.html [Accessed 16 November 2024].
14. Anon, 2022. Pandas: Filter rows/columns by labels with filter() [online]. Nkmk.me. Available at: https://note.nkmk.me/en/python-pandas-filter/ [Accessed 16 November 2024].
15. Anon, 2023. Pandas: Extract rows that contain specific strings from a DataFrame [online]. Nkmk.me. Available at: https://note.nkmk.me/en/python-pandas-str-contains-match/ [Accessed 16 November 2024].
16. Anon, 2016. Graph plotting in python [online]. GeeksforGeeks. Available at: https://www.geeksforgeeks.org/graph-plotting-in-python-set-1/ [Accessed 16 November 2024].
17. Schimansky, T., CustomTkinter: A modern and customizable python UI-library based on Tkinter. Available at: https://github.com/TomSchimansky/CustomTkinter [Accessed 16 November 2024]
18. Anon, CTkScrollableFrame [online]. Tomschimansky.com. Available at: https://customtkinter.tomschimansky.com/documentation/widgets/scrollableframe/ [Accessed 16 November 2024].
19. Anon, 2018. Class diagram [online]. GeeksforGeeks. Available at: https://www.geeksforgeeks.org/unified-modeling-language-uml-class-diagrams/ [Accessed 16 November 2024].
20. Anon, Pandas tutorial [online]. W3schools.com. Available at: https://www.w3schools.com/python/pandas/default.asp [Accessed 16 November 2024].
21. Anon, 2020. Python tkinter - MessageBox widget [online]. GeeksforGeeks. Available at: https://www.geeksforgeeks.org/python-tkinter-messagebox-widget/ [Accessed 16 November 2024].

### Youtube videos:

22. https://www.youtube.com/watch?v=ibf5cx221hk
23. https://www.youtube.com/watch?v=Y0HN9tdLuJo
24. https://www.youtube.com/watch?v=yk9ZhoLdINo
25. https://www.youtube.com/watch?v=zstcMt9_80w&list=PLfZw_tZWahjzv9-aBt_lvcmIlCtlqaFge&index=3
