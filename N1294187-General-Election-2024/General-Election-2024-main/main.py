## importing liabarys ##

import customtkinter

from tkinter import *

from tkinter import messagebox

import pandas as pd

from pandastable import Table

import matplotlib.pyplot as plt

from PIL import Image

## createing class for GUI ##

class App(customtkinter.CTk):

    def __init__(self):

        super().__init__()

        ## adding properties of the window ##

        self.geometry("1200x900")

        self.title("2024 General Election")

        self.resizable(False, False)

        ## addishinal verables ##

        self.protocol("WM_DELETE_WINDOW", self.When_Closed_Event)

        self.hamburger_button_has_been_pressed_before = 0

        self.hamburger_image = customtkinter.CTkImage(Image.open("hamburger_menu.png"), size = (70, 70))

        ## Home menu items ##

        self.home_menu_frame = customtkinter.CTkFrame(self, width = 1000, height = 900)
        self.home_menu_frame.place(x = 235, y = 0)

        self.home_menu_banner = customtkinter.CTkLabel(self.home_menu_frame, text = "Home", font = ("roboto", 50), height = 100, width = 1050, bg_color = "#8A063C", text_color = "white")
        self.home_menu_banner.place(x = 0, y = 0)

        self.display_box = customtkinter.CTkLabel(self.home_menu_frame, text = "To use this program, go to the election menu and there you will find filters that you can use to find specific information about how different parties did in the election and more. When using the filters you can use just 1 or up to 3 different filters. Note that you can not use the region and country filter at the same time because this can cause errors. In addition to this, when using the filters, there sometimes may be no result because, for example, if you filter how the SNP did in England, there won't be any results because they don't run in England.", font = ("roboto", 20), height = 300, width = 900, anchor = "w", wraplength = 900, bg_color = "#8A063C", text_color = "white")
        self.display_box.place(x = 25, y = 125)

        self.hamburger_menu_button = customtkinter.CTkButton(self, text = "", height = 100, width = 235, corner_radius = 0, command = self.Hamburger_Menu_Button_Pressed, hover_color = "#65042B", fg_color = "#8A063C", image = self.hamburger_image)
        self.hamburger_menu_button.place(x = 0, y = 0)

        ## hamburger menu items ##

        self.hamburger_menu_frame = customtkinter.CTkFrame(self, width = 233, height = 900,)

        self.hamburger_menu_home_button = customtkinter.CTkButton(self.hamburger_menu_frame, text = "Home", font = ("roboto", 30), width = 233, height = 100, command = self.Opening_Home_Menu, hover_color = "#65042B", fg_color = "#8A063C")

        self.hamburger_menu_election_data_button = customtkinter.CTkButton(self.hamburger_menu_frame, text = "Election Data", font = ("roboto", 30), width = 233, height = 100, command = self.Opening_Election_Data_Menu, hover_color = "#65042B", fg_color = "#8A063C")

        self.hamburger_menu_settings_button = customtkinter.CTkButton(self.hamburger_menu_frame, text = "Settings", font = ("roboto", 30), width = 233, height = 100, command = self.Opening_Settings_Menu, hover_color = "#65042B", fg_color = "#8A063C")
    
    ## functions ##

    def When_Closed_Event(self):

        if messagebox.askyesno("Exit?", "Are you sure that you want to close. Make sure that you have saved if you wanted to. Goodbye :)"):

            self.destroy()


    ## function to bring up hamburger menu ##

    def Hamburger_Menu_Button_Pressed(self):

        if self.hamburger_button_has_been_pressed_before == 0:

            self.hamburger_menu_frame.place(x = 0, y = 100)

            self.hamburger_menu_home_button.place(x = 0, y = 5)

            self.hamburger_menu_election_data_button.place(x = 0, y = 110)

            self.hamburger_menu_settings_button.place(x = 0, y = 700)

            self.hamburger_button_has_been_pressed_before = 1

        else:

            self.hamburger_menu_frame.place_forget()

            self.hamburger_button_has_been_pressed_before = 0

    ## function for opening the election data menu ##

    def Opening_Election_Data_Menu(self):

        self.hamburger_menu_frame.place_forget()

        self.home_menu_frame.place_forget()

        self.hamburger_button_has_been_pressed_before = 0

        Election_Data_Menu(self).place(x = 235, y = 0)

        Settings_Menu(self).place_forget()

    ## function for opening home menu ##

    def Opening_Home_Menu(self):

        self.hamburger_menu_frame.place_forget()

        self.hamburger_button_has_been_pressed_before = 0

        Election_Data_Menu(self).place_forget()

        Settings_Menu(self).place_forget()

        self.home_menu_frame.place(x = 235, y = 0)

        self.home_menu_frame.tkraise()

    ## function for opening settings menu ##

    def Opening_Settings_Menu(self):

        self.hamburger_menu_frame.place_forget()

        self.home_menu_frame.place_forget()

        Election_Data_Menu(self).place_forget()

        self.hamburger_button_has_been_pressed_before = 0

        Settings_Menu(self).place(x = 235, y = 0) 



## createing class for showing geniral election results ##

class Election_Data_Menu(customtkinter.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(width = 1000, height = 900)

        pd.options.display.max_rows = 700

        ## defining verables for text box and drop down menu ##

        self.parties_drop_down_verable = customtkinter.StringVar(value = "N/A")

        self.constituency_type_drop_down_verable = customtkinter.StringVar(value = "N/A")

        self.country_drop_down_verable = customtkinter.StringVar(value = "N/A")

        self.regon_drop_down_verable = customtkinter.StringVar(value = "N/A")

        ## outher verables ## 

        self.parties_filter_result = "/"

        self.constituency_type_filter_result = "/"

        self.country_filter_result = "/"

        self.regon_filter_result = "/"

        self.num_of_votes_plot = 0

        self.add_plot = 0

        ## menu items for election data menu ##

        self.election_data_banner = customtkinter.CTkLabel(self, text = "Election Data", font = ("roboto", 50), height = 100, width = 1050, bg_color = "#8A063C", text_color = "white")
        self.election_data_banner.place(x = 0, y = 0)

        self.filters_label = customtkinter.CTkLabel(self, text = "Filters", font = ("roboto", 30), bg_color = "#8A063C", height = 50, width = 400, text_color = "white")
        self.filters_label.place(x = 80, y = 150)

        self.parties_label = customtkinter.CTkLabel(self, text = "Parties", font = ("roboto", 20), bg_color = "#8A063C", height = 50, width = 190, text_color = "white")
        self.parties_label.place(x = 80, y = 220)

        self.parties_drop_down_menu = customtkinter.CTkComboBox(self, font = ("roboto", 20), height = 50, width = 190, values = ["N/A", "Labour", "Conservitive", "Reform UK", "Liberal Democrats", "Greens", "Scottish National Party", "DUP", "SF", "APNI", "IND", "PC", "SDLP", "SPK", "TUV", "UUP"], variable = self.parties_drop_down_verable, bg_color = "#8A063C", fg_color = "#8A063C", button_color = "#8A063C", dropdown_fg_color	= "#8A063C", dropdown_font = ("roboto", 20), border_color = "#8A063C", button_hover_color = "#65042B", dropdown_hover_color = "#65042B", text_color = "white", dropdown_text_color = "white")
        self.parties_drop_down_menu.place(x = 80, y = 280)

        self.constituency_type_label = customtkinter.CTkLabel(self, text = "Constituency Type", font = ("roboto", 20), bg_color = "#8A063C", height = 50, width = 190, text_color = "white")
        self.constituency_type_label.place(x = 290, y = 220)

        self.constituency_type_drop_down_menu = customtkinter.CTkComboBox(self, font = ("roboto", 20), height = 50, width = 190, values = ["N/A", "County", "Burgh", "Borough"], variable = self.constituency_type_drop_down_verable, bg_color = "#8A063C", fg_color = "#8A063C", button_color = "#8A063C", dropdown_fg_color	= "#8A063C", dropdown_font = ("roboto", 20), border_color = "#8A063C", button_hover_color = "#65042B", dropdown_hover_color = "#65042B", text_color = "white", dropdown_text_color = "white")
        self.constituency_type_drop_down_menu.place(x = 290, y = 280)

        self.country_label = customtkinter.CTkLabel(self, text = "Country", font = ("roboto", 20), bg_color = "#8A063C", height = 50, width = 190, text_color = "white")
        self.country_label.place(x = 80, y = 340)

        self.country_drop_down_menu = customtkinter.CTkComboBox(self, font = ("roboto", 20), height = 50, width = 190, values = ["N/A", "England", "Scotland", "Wales", "Northan Ireland"], variable = self.country_drop_down_verable, bg_color = "#8A063C", fg_color = "#8A063C", button_color = "#8A063C", dropdown_fg_color	= "#8A063C", dropdown_font = ("roboto", 20), border_color = "#8A063C", button_hover_color = "#65042B", dropdown_hover_color = "#65042B", text_color = "white", dropdown_text_color = "white")
        self.country_drop_down_menu.place(x = 80, y = 400)

        self.regon_label = customtkinter.CTkLabel(self, text = "Regon", font = ("roboto", 20), bg_color = "#8A063C", height = 50, width = 190, text_color = "white")
        self.regon_label.place(x = 290, y = 340)

        self.regon_drop_down_menu = customtkinter.CTkComboBox(self, font = ("roboto", 20), height = 50, width = 190, values = ["N/A", "Wales", "Scotland", "West Midlands", "South East", "East Midlands", "North West", "London", "Yorkshire and The Humber", "South West", "North West", "East of England", "Northan Ireland"], variable = self.regon_drop_down_verable, bg_color = "#8A063C", fg_color = "#8A063C", button_color = "#8A063C", dropdown_fg_color	= "#8A063C", dropdown_font = ("roboto", 20), border_color = "#8A063C", button_hover_color = "#65042B", dropdown_hover_color = "#65042B", text_color = "white", dropdown_text_color = "white")
        self.regon_drop_down_menu.place(x = 290, y = 400)

        self.constituency_label = customtkinter.CTkLabel(self, text = "Constituency Search", font = ("roboto", 30), bg_color = "#8A063C", height = 50, width = 400, text_color = "white")
        self.constituency_label.place(x = 500, y = 150)

        self.constituency_text_box = customtkinter.CTkTextbox(self, font = ("roboto", 30), height = 50, width = 400, )
        self.constituency_text_box.place(x = 500, y = 220)

        self.constituency_search_button = customtkinter.CTkButton(self, text = "Constituency Search", font = ("roboto", 30), height = 50, width = 400, command = self.Constituency_Search_Function, hover_color = "#65042B", fg_color = "#8A063C") 
        self.constituency_search_button.place(x = 500, y = 280)

        self.search_button = customtkinter.CTkButton(self, text = "Search", font = ("roboto", 30), height = 50, width = 400, command = lambda: self.Search_File(self.parties_filter_result, self.constituency_type_filter_result, self.regon_filter_result, self.country_filter_result), hover_color = "#65042B", fg_color = "#8A063C") 
        self.search_button.place(x = 80, y = 460)

        self.num_of_votes_button = customtkinter.CTkButton(self, text = "Display number of votes", font = ("roboto", 30), height = 50, width = 400, command = self.Show_Num_Of_Votes_Function, hover_color = "#65042B", fg_color = "#8A063C")
        self.num_of_votes_button.place(x = 500, y = 460)

        self.show_mps_button = customtkinter.CTkButton(self, font = ("roboto", 20), height = 110, width = 190, text = "Show MPS", command = self.Show_MPS_Function, hover_color = "#65042B", fg_color = "#8A063C")
        self.show_mps_button.place(x = 500, y = 340)

        self.show_constituencys_button = customtkinter.CTkButton(self, font = ("roboto", 20), height = 110, width = 190, text = ("Show" + "\n" + "Constituencys"), command = self.Show_Constituencys_Function, hover_color = "#65042B", fg_color = "#8A063C")
        self.show_constituencys_button.place(x = 710, y = 340)

    ## functions ##

    ## function for opening CSV file ##

    def Opening_Csv_File(self):

        try:

            self.data = pd.read_csv("FullDataFor2024.csv")

        except:

            messagebox.showerror("File Error", "The CSV file with the data can not be found. Please make sure that the CSV file with the data is in the same folder as the program. If that is the case make sure that the file is called FullDataFor2024")

    ## function to filter out the First party ##

    def Parties_Drop_Down_Function(self, parties_drop_down_verable, parties_filter_result):

        self.parties_drop_down_verable = self.parties_drop_down_menu.get()

        if self.parties_drop_down_verable == "N/A":

            self.parties_filter_result = "N/A"

        elif self.parties_drop_down_verable == "Labour":

            self.parties_filter_result = "Lab"

        elif self.parties_drop_down_verable == "Conservitive":

            self.parties_filter_result = "Con"

        elif self.parties_drop_down_verable == "Reform UK":

            self.parties_filter_result = "RUK"

        elif self.parties_drop_down_verable == "Liberal Democrats":

            self.parties_filter_result = "LD"

        elif self.parties_drop_down_verable == "Greens":

            self.parties_filter_result = "Green"

        elif self.parties_drop_down_verable == "Scottish National Party":

            self.parties_filter_result = "SNP"

        elif self.parties_drop_down_verable == "DUP":

            self.parties_filter_result = "DUP"

        elif self.parties_drop_down_verable == "SF":

            self.parties_filter_result = "SF"

        elif self.parties_drop_down_verable == "APNI":

            self.parties_filter_result = "APNI"

        elif self.parties_drop_down_verable == "IND":

            self.parties_filter_result = "Ind"

        elif self.parties_drop_down_verable == "PC":

            self.parties_filter_result = "PC"

        elif self.parties_drop_down_verable == "SDLP":

            self.parties_filter_result = "SDLP"

        elif self.parties_drop_down_verable == "SPK":

            self.parties_filter_result = "Spk"

        elif self.parties_drop_down_verable == "TUV":

            self.parties_filter_result = "TUV"

        elif self.parties_drop_down_verable == "UUP":

            self.parties_filter_result = "UUP"

    ## this function is for processing the result for the country drop down menu ## 

    def Country_Drop_Down_Function(self, country_drop_down_verable, country_filter_result):

        self.country_drop_down_verable = self.country_drop_down_menu.get()

        if self.country_drop_down_verable == "N/A":

            self.country_filter_result = "N/A"

        elif self.country_drop_down_verable == "England":

            self.country_filter_result = "England"

        elif self.country_drop_down_verable == "Scotland":

            self.country_filter_result = "Scotland"

        elif self.country_drop_down_verable == "Wales":

            self.country_filter_result = "Wales"

        elif self.country_drop_down_verable == "Northan Ireland":

            self.country_filter_result = "Northern Ireland"

    ## this function is for processing the result for the regon drop down menu ## 

    def Regon_Drop_Down_Function(self, regon_drop_down_verable, regon_filter_result):

        self.regon_drop_down_verable = self.regon_drop_down_menu.get()

        if self.regon_drop_down_verable == "N/A":

            self.regon_filter_result = "N/A"

        elif self.regon_drop_down_verable == "Wales":

            self.regon_filter_result = "Wales"

        elif self.regon_drop_down_verable == "Scotland":

            self.regon_filter_result = "Scotland"

        elif self.regon_drop_down_verable == "West Midlands":

            self.regon_filter_result = "West Midlands"

        elif self.regon_drop_down_verable == "South East":

            self.regon_filter_result = "South East"

        elif self.regon_drop_down_verable == "East Midlands":

            self.regon_filter_result = "East Midlands"

        elif self.regon_drop_down_verable == "North West":

            self.regon_filter_result = "North West"

        elif self.regon_drop_down_verable == "London":

            self.regon_filter_result = "London"

        elif self.regon_drop_down_verable == "Yorkshire and The Humber":

            self.regon_filter_result = "Yorkshire and The Humber"

        elif self.regon_drop_down_verable == "South West":

            self.regon_filter_result = "South West"

        elif self.regon_drop_down_verable == "North West":

            self.regon_filter_result = "North West"

        elif self.regon_drop_down_verable == "East of England":

            self.regon_filter_result = "East of England"

        elif self.regon_drop_down_verable == "Northan Ireland":

            self.regon_filter_result = "Northern Ireland"

    ## this function is for processing the result for the Constituency Type drop down menu ## 
    
    def Constituency_Type_Drop_Down_Function(self, constituency_type_drop_down_verable, constituency_type_filter_result):

        self.constituency_type_drop_down_verable = self.constituency_type_drop_down_menu.get()

        if self.constituency_type_drop_down_verable == "N/A":

            self.constituency_type_filter_result = "N/A"

        elif self.constituency_type_drop_down_verable == "County":

            self.constituency_type_filter_result = "County"

        elif self.constituency_type_drop_down_verable == "Burgh":

            self.constituency_type_filter_result = "Burgh"

        elif self.constituency_type_drop_down_verable == "Borough":

            self.constituency_type_filter_result = "Borough"

    ## this function gets all of the data from the filters and then searches the file based on the filters ##

    def Search_File(self, parties_filter_result, constituency_type_filter_result, regon_filter_result, country_filter_result):

        self.Parties_Drop_Down_Function(self, self.parties_filter_result)

        self.Country_Drop_Down_Function(self, self.country_filter_result)

        self.Regon_Drop_Down_Function(self, self.regon_filter_result)

        self.Constituency_Type_Drop_Down_Function(self, self.constituency_type_filter_result)

        self.Opening_Csv_File()

        self.filter_result = self.data

        if self.country_filter_result == "N/A":

            self.validashion_value = 0

        else:

            self.validashion_value = 1

        if self.regon_filter_result == "N/A":

            self.validashion_value_2 = 0

        else:

            self.validashion_value_2 = 1

        self.total_validashion = self.validashion_value + self.validashion_value_2

        if self.total_validashion == 2:

            return messagebox.showerror("Filter Error", "You can not filter country and regon becouse this can cause a conflict for example: the East Midlands is only in england and not other countrys")

        if self.constituency_type_filter_result == "N/A":

            self.validashion_value_for_constituency_type = 1

        else:

            self.validashion_value_for_constituency_type = 0

        if self.parties_filter_result == "N/A":

            self.validashion_value_for_parties = 1

        else:

            self.validashion_value_for_parties = 0

        if self.regon_filter_result == "N/A":

            self.validashion_value_for_regon = 1

        else:

            self.validashion_value_for_regon = 0

        if self.country_filter_result == "N/A":

            self.validashion_value_for_country = 1

        else:

            self.validashion_value_for_country = 0

        self.total_validashion_for_filters = self.validashion_value_for_constituency_type + self.validashion_value_for_country + self.validashion_value_for_regon + self.validashion_value_for_parties
        
        self.total_validashion_for_filters_2 = self.validashion_value_for_country + self.validashion_value_for_regon 
        
        if self.total_validashion_for_filters == 3:

            if self.parties_filter_result != "N/A":

                self.overall_filter_result = self.filter_result[self.filter_result["First party"] == self.parties_filter_result]

            elif self.constituency_type_filter_result != "N/A":

                self.overall_filter_result = self.filter_result[self.filter_result["Constituency type"] == self.constituency_type_filter_result]

            elif self.regon_filter_result != "N/A":

                self.overall_filter_result = self.filter_result[self.filter_result["Region name"] == self.regon_filter_result]

            elif self.country_filter_result != "N/A":

                self.overall_filter_result = self.filter_result[self.filter_result["Country name"] == self.country_filter_result]

        elif self.total_validashion_for_filters == 2:

            if self.parties_filter_result == "N/A":

                if self.country_filter_result == "N/A":

                    self.overall_filter_result = self.filter_result[(self.filter_result["Constituency type"] == self.constituency_type_filter_result) & (self.filter_result["Region name"] == self.regon_filter_result)]

                else:

                    self.overall_filter_result = self.filter_result[(self.filter_result["Constituency type"] == self.constituency_type_filter_result) & (self.filter_result["Country name"] == self.country_filter_result)]

            elif self.constituency_type_filter_result == "N/A":

                if self.country_filter_result == "N/A":

                    self.overall_filter_result = self.filter_result[(self.filter_result["First party"] == self.parties_filter_result) & (self.filter_result["Region name"] == self.regon_filter_result)]

                else:

                    self.overall_filter_result = self.filter_result[(self.filter_result["First party"] == self.parties_filter_result) & (self.filter_result["Country name"] == self.country_filter_result)]

            
            elif self.total_validashion_for_filters_2 == 2:

                self.overall_filter_result = self.filter_result[(self.filter_result["First party"] == self.parties_filter_result) & (self.filter_result["Constituency type"] == self.constituency_type_filter_result)]
        

        elif self.total_validashion_for_filters == 1:

            if self.regon_filter_result == "N/A":

                self.overall_filter_result = self.filter_result[(self.filter_result["First party"] == self.parties_filter_result) & (self.filter_result["Constituency type"] == self.constituency_type_filter_result) & (self.filter_result["Country name"] == self.country_filter_result)]

            else:

                self.overall_filter_result = self.filter_result[(self.filter_result["First party"] == self.parties_filter_result) & (self.filter_result["Constituency type"] == self.constituency_type_filter_result) & (self.filter_result["Region name"] == self.regon_filter_result)]      

        if self.overall_filter_result.empty == True:

            return messagebox.showerror("Filter Error", "No data could be found based on these filters. Please change your filters and try again. Keep in mind there may not be a result because if you filter how the SNP did in England, there won't be any results because they don't run in England.")

        self.num_of_votes_plot = 0

        self.add_plot = 0
        
        Election_Data_Frame_For_Data(self)

    ## this function show the Constituencys ##

    def Show_Constituencys_Function(self):

        self.Opening_Csv_File()

        self.filter_result = self.data

        self.add_plot = 0

        self.overall_filter_result = self.filter_result.filter(items = ["Constituency name"], axis = 1)

        Election_Data_Frame_For_Data(self)

    ## this function shows the MPS ##
    
    def Show_MPS_Function(self):

        self.Opening_Csv_File()

        self.filter_result = self.data

        self.add_plot = 0

        self.num_of_votes_plot = 0

        self.overall_filter_result = self.filter_result.filter(items = ["Member first name", "Member surname", "Member gender"], axis = 1)

        Election_Data_Frame_For_Data(self)

    ## shows just 1 perticular row with the infomation about that consitancy and show how may votes where cast and put that into a pie chart ##
    
    def Constituency_Search_Function(self):

        self.Opening_Csv_File()

        self.filter_result = self.data

        self.add_plot = 1

        self.num_of_votes_plot = 0

        self.constituency_text = self.constituency_text_box.get("1.0","end-1c")

        self.overall_filter_result = self.filter_result[self.filter_result["Constituency name"] == self.constituency_text]

        if self.overall_filter_result.empty == True:

            return messagebox.showerror("Search Error", "Make sure that you are spelling the Constituency name correctly and make sure you are includeing any captitals that are needed. To check the Constituencys press the Show Constituencys to see the spelling and then try agian.")

        Election_Data_Frame_For_Data(self)

     ## shows the turnout ##

    def Show_Num_Of_Votes_Function(self):

        self.Opening_Csv_File()

        self.filter_result = self.data

        self.overall_filter_result = self.data.filter(items = ["Electorate", "Valid votes"], axis = 1)

        self.num_of_votes_plot = 1

        self.add_plot = 0

        Election_Data_Frame_For_Data(self)

## class to display the filter results ##

class Election_Data_Frame_For_Data(customtkinter.CTkScrollableFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(width = 930, height = 350)

        ## this self.place below is placeing the Election_Data_Frame_For_Data onto the window ##

        self.place(x = 0, y = 520)

        ## menu items ##

        self.num_of_seats = str(len(parent.overall_filter_result.axes[0]))

        self.grid_rowconfigure(1, weight = 10)

        self.grid_columnconfigure(0, weight = 10)

        if parent.num_of_votes_plot == 0:

            self.total_num_of_seats_lable = customtkinter.CTkLabel(self, font = ("roboto", 20), bg_color = "#8A063C", height = 50, width = 200, text = ("Total Number of Seats: " + self.num_of_seats), text_color = "white", )
            self.total_num_of_seats_lable.grid(column = 0, row = 0, sticky = "w")

            self.frame_for_table_results = customtkinter.CTkFrame(self, width = 930, height = 350)
            self.frame_for_table_results.grid(column = 0, row = 1, sticky = "news", pady = 10, )

            self.table_results = Table(self.frame_for_table_results, dataframe = parent.overall_filter_result, showtoolbar = True, showstatusbar = True, width = 930, height = 300)
            self.table_results.show()

        ## this if statement will be activated when the Constituency_Search_Function is called and it will gather all of the data and then display a pie chart ##

        if parent.add_plot == 1:

            self.parties = ["Lab", "Con", "LD", "RUK", "Green", "SNP", "PC", "DUP", "SF", "SDLP", "UUP", "APNI"]

            self.data_for_pie_chart = parent.overall_filter_result.filter(items = ["Lab", "Con", "LD", "RUK", "Green", "SNP", "PC", "DUP", "SF", "SDLP", "UUP", "APNI"], axis = 1, )

            self.data_for_pie_chart = self.data_for_pie_chart.to_string(index = False, header = False)

            self.data_for_pie_chart = self.data_for_pie_chart.split(" ", 12)

            for items in range(len(self.data_for_pie_chart)):

                self.data_for_pie_chart[items] = self.data_for_pie_chart[items].replace(",", "")

                self.data_for_pie_chart[items] = int(self.data_for_pie_chart[items])

            plt.pie(self.data_for_pie_chart, autopct = lambda p: '{:.1f}%'.format(round(p)) if p > 0 else '', )

            plt.legend(title = "Parties", labels = self.parties, bbox_to_anchor=(0.001, 1))

            plt.show()

        ## when the Show_Num_Of_Votes_Function is called this if statement will run which will display a pie chart showing the number of votes casted and the possible number of voters ##

        if parent.num_of_votes_plot == 1:

            self.lables_for_pie_chart = ["Number Of People That Voted", "Possible Extra votes"]

            self.data_for_pie_chart_1 = parent.overall_filter_result.filter(items = ["Electorate"])

            self.data_for_pie_chart_1 = self.data_for_pie_chart_1.to_string(index = False, header = False)

            self.data_for_pie_chart_1 = self.data_for_pie_chart_1.split("\n")

            self.data_for_pie_chart_2 = parent.overall_filter_result.filter(items = ["Valid votes"])

            self.data_for_pie_chart_2 = self.data_for_pie_chart_2.to_string(index = False, header = False)

            self.data_for_pie_chart_2 = self.data_for_pie_chart_2.split("\n")

            for items in range(len(self.data_for_pie_chart_1)):

                self.data_for_pie_chart_1[items] = self.data_for_pie_chart_1[items].replace(",", "")

                self.data_for_pie_chart_1[items] = int(self.data_for_pie_chart_1[items])

            for items in range(len(self.data_for_pie_chart_2)):

                self.data_for_pie_chart_2[items] = self.data_for_pie_chart_2[items].replace(",", "")

                self.data_for_pie_chart_2[items] = int(self.data_for_pie_chart_2[items])

            self.turnout = []

            self.turnout.append(sum(self.data_for_pie_chart_1)) 
            
            self.turnout.append(sum(self.data_for_pie_chart_2))

            plt.pie(self.turnout, labels = self.lables_for_pie_chart, autopct = "%1.1f%%")

            plt.show()


## class for the settings menu frame ##

class Settings_Menu(customtkinter.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(width = 1000, height = 900)

        ## verables for options ##

        self.theme_drop_down_verable = customtkinter.StringVar(value = "System")

        ## settings menu items ##

        self.settings_menu_banner = customtkinter.CTkLabel(self, text = "Settings", font = ("roboto", 50), height = 100, width = 1050, bg_color = "#8A063C", text_color = "white")
        self.settings_menu_banner.place(x = 0, y = 0)

        self.theme_label = customtkinter.CTkLabel(self, text = "Theme", font = ("roboto", 20), bg_color = "#8A063C", height = 50, width = 190, text_color = "white")
        self.theme_label.place(x = 0, y = 140)

        self.drop_down_for_theme = customtkinter.CTkComboBox(self, font = ("roboto", 20), height = 50, width = 190, values = ["System", "Dark", "Light"], variable = self.theme_drop_down_verable, command = self.Theme_Change, bg_color = "#8A063C", fg_color = "#8A063C", button_color = "#8A063C", dropdown_fg_color	= "#8A063C", dropdown_font = ("roboto", 20), border_color = "#8A063C", button_hover_color = "#65042B", dropdown_hover_color = "#65042B", text_color = "white", dropdown_text_color = "white")
        self.drop_down_for_theme.place(x = 0, y = 200)

    ## functions ##

    ## function to change what theme the program is ##

    def Theme_Change(self, theme_drop_down_verable):

        self.theme_drop_down_verable = self.drop_down_for_theme.get()

        if self.theme_drop_down_verable == "System":

            customtkinter.set_appearance_mode("system")

        elif self.theme_drop_down_verable == "Dark":

            customtkinter.set_appearance_mode("dark")

        elif self.theme_drop_down_verable == "Light":

            customtkinter.set_appearance_mode("light")

## initiliseing the GUI ##

App = App()
App.mainloop()