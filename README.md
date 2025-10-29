# BASIC GEN EXPRESSION ANALYZER

#### Description:
I am a biologist, so for my final CS50P project, I thought I should incorporate something related to my career. I have experience in the biostatistical analysis of genetic data, so I thought about replicating the analyses I did in my thesis with my final project. However, I soon realized that this idea could be very complex and would require more time and effort than necessary. Therefore, I decided on a program that would be a basic gene expression analyzer, with file validation and user interaction functions.

Although this program was designed and tested with a biological focus, it actually works as an analyzer for any type of tabular data loaded into a CSV file.

To achieve this goal, I used AI to search for possible libraries that would allow me to fulfill this purpose, as well as their documentation to identify the functions/methods to use.

Finally, I decided to use the Pandas library, which would facilitate the handling and processing of data in a CSV file, Seaborn together with Matplotlib.pyplot to implement a command to create a simple bar chart, and some other libraries already known thanks to the course, such as sys, os an tabulate, to exit the program, perform some validations of the file uploaded by the user and show infromation as a table in the terminal.

This program supports 4 core functions accesible via commands:

1. load: Loads the source data from a .csv file into the program.
2. mean: Calculate the avarage(mean) value for selected numerical values (columns), with an optinal feature to group the mean values by some categorie (another column).
3. plot: Creates a bar chart using either the raw loaded data or the result from the last mean calculation. This could be usefull to visualize comparision between different variables.
4. h/f: Displays a help menu with the available commands with their descriptions/finishes de program.

#### Structure and files:

1. project.py (main program): This file contains the functions that run the program. It contains 8 functions:

- main(): Starts the program and handels all the user commands and the resulting function activations. If the loading process was succesfull it assigns the result to a variable and prints indicates the user that the file was succesfully loaded. In the mean command it calls mean() if there is some valid file previously loaded, then is stores the result of mean() in a variable. In the plot command, it aks the user witch data they want to plot if there is some mean() result previuosly stored and then calls te plot_bar() function passing he corresponding dataframe, it theres not mean() result then it automatically proceeds with the plot_var() function.

- welcome(): Welcomes the user with a the name of the program (basic gen expression analyzer) and telling the user to type h for getting the help menu with all the features of the program.

- help_menu(): prints a table using tabulate with the available commands and their respective description.

- load(): Asks the user for a files name or path and validates it. It checks if the file exists or is empty using os.path, if its in CSV format using .endswith(), then reads the file with pandas(read_csv) and checks again if its empty (.empty) or if it has at list one column (.columns). While testing this function with my sample file with real expression values, i identified some problems that might arise, like a read error or the worng identification of columns with numbers if they were decimals with commas instead of dots. To handle this a use some exceptions and import the _csv modul to handel _csv.Error when the engine doesnt identify the sepration simbol and I also introduce some code to take all the 'objetct'-type columns and try to replace commmas for dots and then convert that item/value to a float, so all the numeric values could ve identify later. Then if there is no error it returns the loaded data as a DataFrame.

- ask_columns(): this function is in charge of asking the user for variables/columns in their loaded CSV. This receives two arguments: the dataframe and a preset prompt(to ask the user). The user can input multiple variables separated by commas, then if theres any input, they get splitted and stored in a valid and invalid list so they can then be showed(print) to the user. Finally thefunction returns the list with the names of the valid columns.

- ask_groupby(): this function is in charge of asking the user if they want to choose grouping variables. This checks the response of the user and if its positive it makes use of ask_columns() to get the columns and then returns them.

- mean(): this function use the dataframe loaded and calculates the values means (.mean()) by columns and if the user wants it, it groups the calulation by some of the variable(s) in the dataframe. This function uses ask_colmuns to get the variables(columns) to calculate means, and then valids if theres any input and if at list one of the columns has numeric values. Then asks the user if they want to calculate the grouped means with ask_groupby(). If the user says no, then it proceeds to calculate the mean of each numeric valid column selected, prints a table with the values calculated with tabulate and returns this values as a Series. If the user choose to group, then it groups the values with .groupby(), calculate the means with .means(), prints a table with the results values with tabulate and then returns them as a DataFrame.

- plot(): this function is in charge of asking the user for the X and Y axis variable (just one for each) using ask_columns(), aksing for a grouping variable to color the bars with ask_groupby() and then creates the plot with seaborn, edits it and saves it with matplotlib. This function validates that the Y-axis variable is always numeric, to proceed with the plot. Using .figure() it creates a blank canvas for the plot thats is then created by .barplot. With some methods like .title(), .x/ylabel() and .tight_layout() it imporves the looks of the plot, writing a title and labels with is corresponding variables and tightening the content. At this piont my first approach was to show the plot to the user in an emerging tab with plt.show() but it wasnt working. Then after a fast research i found that it was do to the virtual codespace of CS50 that wasnt compatible with this feature, so I decided to use the 'Agg' Backend and .savefig() to save the plot as an image in a file so the user can open it without any problem. Also if theres any error while generetaing the plot this function handels it.


