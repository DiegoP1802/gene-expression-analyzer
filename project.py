from tabulate import tabulate
import pandas as pd
import sys
import os
import _csv
import matplotlib
matplotlib.use('Agg')
import seaborn as sns
import matplotlib.pyplot as plt

def main():
    '''Main function to run the command-line interface.'''
    welcome()
    data_frame = None
    last_means = None
    while True:
        command = input('Command: ').lower().strip()

        if command == 'h':
            help_menu()

        elif command == 'load':
            loaded_data = load_csv()
            if loaded_data is not None:
                data_frame = loaded_data
                print(f'\n!Your file was succesfully loaded¡ {data_frame.shape[0]} rows and {data_frame.shape[1]} columns found.\n')

        elif command == 'mean':
            if data_frame is None:
                print('Please load a file first. (Command: load)\n')
            else:
                last_means = calculate_mean(data_frame)

        elif command == 'plot':
            if data_frame is None:
                print('\nPlease load a file first. (Command: load)\n')
                continue

            if last_means is None:
                plot_bar(data_frame)

            else:
                print('\nWhat data would you like to plot?\n')
                print(' 1. Raw loaded data.')
                print(' 2. Last calculated means.')

                while True:
                    plot_choice = input('\nChoose an option: ').strip()

                    if plot_choice in ['1','1.']:
                        plot_bar(data_frame)
                        break
                    elif plot_choice in ['2','2.']:
                        plot_bar(last_means)
                        break
                    else:
                        print('Invalid option. Please try again.')

        elif command == 'f':
            sys.exit(f'\nThanks for using our Gene Expression Analyzer!\n')

        else:
            print(f'\nInvalid command. Type h for help.\n')


def welcome():
    '''Displays a welcome message to the user.'''
    title = "BASIC GENE EXPRESSION ANALYZER"
    border_char = "-"
    padding = 4
    border_length = len(title) + padding * 2
    top_bottom = "+" + border_char * border_length + "+"
    middle = f"|{' ' * padding}{title}{' ' * padding}|"
    print(f'\n{top_bottom}')
    print(middle)
    print(f'{top_bottom}\n')
    print('Type h for help or f to finish\n')


def help_menu():
    '''Displays the help menu with available commands.'''
    commands = [
        ['load', 'Load your.csv file with gene expression data (or other type of data).'],
        ['mean', 'Calculate mean expression of selected variables, optionally by groups.'],
        ['plot', 'Generate a bar plot of selected variables.'],
        ['f', 'Finish the program.'],
    ]
    print(f"\n{tabulate(commands, headers=['Commands', 'Description'], tablefmt='fancy_grid')}\n")


def load_csv(file=None):
    '''
    Prompts the user for a CSV file path, validates it, and loads it into a pandas DataFrame.
    Handles various erros like file not found, empty file, or incorrect format.
    '''
    file = input('\nWhat is your .csv file path or name?: ')
    if not file.endswith('.csv'):
        print('\n   Error: File is not a CSV.\n')
        return None
    elif not os.path.exists(file):
        print('\n   Error: File not found.\n')
        return None
    elif not os.path.getsize(file):
        print('\n   Error: The file exists but is empty.\n')
        return None

    try:
        data_frame = pd.read_csv(file, sep=None, engine='python').dropna(how='all')
        if data_frame.empty or len(data_frame.columns) == 0:
            raise ValueError

        for column in data_frame.select_dtypes(include='object'):
            try:
                data_frame[column] = data_frame[column].str.replace(',','.').astype(float)
            except (ValueError, AttributeError):
                continue
        print('\nData Preview: \n')
        print(f'{data_frame.head()}')

        return data_frame

    except Exception as e:
        if isinstance(e, _csv.Error):
            print('\n   Error:Could not determine delimiter. Use a valid separator (e.g., ",").\n')
        elif isinstance(e, ValueError):
            print('\n   Error: File has not valid data or columns.\n')
        else:
            print(f'\n  An Unknown error ocurred: {e}')
    return None


def ask_columns(data_frame, prompt):
    '''
    Ask the user to select one or more columns from the data frame.
    Returns a list of valid column names.
    '''
    print(f"\n  Available variables:\n      {', '.join(data_frame.columns)}\n")
    columns=input(f'{prompt}').strip()

    if not columns:
        print('\n   Error: No variables entered,\n')
        return None

    variables=[variable.strip() for variable in columns.split(',')]
    valid_vars = [v for v in variables if v in data_frame.columns]
    invalid_vars = [v for v in variables if v not in data_frame.columns]

    if invalid_vars:
        print(f"\n  Warning: Variable(s) not found will be ignored: {', '.join(invalid_vars)}")

    if not valid_vars:
        print('\n   Error: None of the entered variables are valid.\n')
        return None

    print(f"\n    Selected variable(s):\n\n   {', '.join(valid_vars)}\n")
    return valid_vars


def ask_groupby(subset):
    '''Ask the users if they want to group data and gets the grouping columns.'''
    while True:
        groups = input('\nDo you want to add a grouping variable for color (hue)? (y/n): ').lower().strip()
        if groups in ['n','no']:
            return None
        elif groups in ['y','yes']:
            return ask_columns(subset, 'Enter grouping variable(s) (comma-separated): ')
        else:
            print('Invalid input. Please enter "y" or "n".')


def calculate_mean(data_frame):
    '''Calculate and displays the mean of selected numeric columns, with optional grouping.'''
    columns = ask_columns(data_frame, 'Enter variable(s) to be analyzed (comma-separated): ')
    if not columns:
        return None

    num_subset = data_frame[columns].select_dtypes(include='number')
    if num_subset.empty:
        print('\n   Error: None of the selected variables are numeric.\n')
        return None

    group_vars = ask_groupby(data_frame)
    if group_vars is None:
        print('\nProceding without grouping. Caculating overall means...\n')
        means = num_subset.mean()
        print(tabulate(means.reset_index(), headers=['Variable', 'Mean'], showindex=False, tablefmt='fancy_grid'))
        return means
    else:
        all_needed_cols = list(set(group_vars + num_subset.columns.tolist()))
        subset = data_frame[all_needed_cols]
        print(f'    Calculating mean groupes by: {', '.join(group_vars)}...\n')
        means = subset.groupby(group_vars)[num_subset.columns].mean().reset_index()
        print(tabulate(means, headers='keys', tablefmt='fancy_grid', showindex=False))
        return means

def plot_bar(data_frame):
    x_var = ask_columns(data_frame, 'Enter a single variable for the X-axis: ')
    if not x_var:
        print('\n   Error: Please enter X-axis variable\n')
        return

    y_var = ask_columns(data_frame, 'Enter a single numeric variable for the Y-axis: ')
    if not y_var:
        print('\n   Error: Please enter Y-axis variable\n')
        return

    x_axis, y_axis = x_var[0], y_var[0]
    if y_axis not in data_frame.select_dtypes(include='number'):
        print(f"\n  Error: The Y-axis variable '{y_axis}' must be numeric.\n")
        return

    hue_axis = None

    while True:
        choice = input('\nDo you want to add a grouping variable for color (hue)? (y/n): ').lower()
        if choice in ['n','no']:
            break
        elif choice in ['y','yes']:
            hue_var = ask_columns(data_frame, 'Enter grouping variable: ')
            if hue_var:
                hue_axis = hue_var[0]
            break
        else:
            print('\n   Invalid input. Please enter "y" or "n".\n')
    try:
        print('\nGenereting plot...')
        plt.figure(figsize=(10,6))

        sns.barplot(data=data_frame, x=x_axis, y=y_axis, hue=hue_axis)

        plt.title(f'Bar Plot of {y_axis} by {x_axis}', fontsize=16)
        plt.xlabel(x_axis, fontsize=12)
        plt.ylabel(y_axis, fontsize=12)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig('plot.png')
        print('\n   Plot saved as: "plot.png".\n')
        return
    except Exception as e:
        print(f'\n  An error ocurred while creating the plor: {e}. Please try again.\n')
        return

if __name__ == "__main__":
    main()
