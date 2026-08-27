import sys
import string
import pandas as pd

def get_python_version():
    python_version = sys.version
    return python_version

get_python_version()

def get_python_path():
    python_path = sys.path
    return python_path

get_python_path()

def combine_values():
    combined_values = "I am running Python " + str(get_python_version()) + " on " + str(get_python_path())
    return combined_values

combine_values()

test_lines = []
def import_file(input_file):
    f = open(input_file)
    for line in f:
        test_lines.append(line)
    #use a for loop, and for each line found in the imported text use list add
    #should i remove the line breaks? like \n' or should i just leave it
import_file("pytest_01_data.txt")

def count_words(list_of_lines):
    string_output = "".join(map(str, list_of_lines))
    words = string_output.split()
    word_count = len(words)
    return word_count
count_words(test_lines)

def get_distinct_words(list_of_lines):

    string_output = "".join(map(str, list_of_lines)).lower()
    after =  string_output.translate(str.maketrans('','',string.punctuation))
    distinct_words = list(set(after.split()))
    return distinct_words

get_distinct_words(test_lines)

def data_type_operations(x):
    str_x = str(x)
    int_x = int(x)
    float_x = float(x)
    complex_x = complex(x) + complex(1j)
    bool_x = bool(42)
    dict= {"str_x": str_x,
        "int_x": int_x,
        "float_x": float_x,
        "complex_x": complex_x,
        "bool_x": bool_x}
    return dict
  
my_data_types = data_type_operations(42)

#task 8 Create a Dictionary of Lists
test_lines = []
my_dictionary_of_lists = {}
import_file("letter-freqs.txt")
for i in range(len(test_lines)):
    test_lines[i] = test_lines[i].translate(str.maketrans('','',"\n"))
    test_lines[i] = test_lines[i].translate(str.maketrans('','',","))
    test_lines[i] = test_lines[i].translate(str.maketrans('','',string.ascii_uppercase[i]))
letterfreq = {}
for i in range(len(string.ascii_uppercase)):
    letterfreq[string.ascii_uppercase[i]] = float(test_lines[i])
print(letterfreq)
for i in range(len(string.ascii_uppercase)):
    my_dictionary_of_lists[string.ascii_uppercase[i]] = [i+1, ord(string.ascii_uppercase[i]), float(letterfreq[string.ascii_uppercase[i]])]

# task 9 convert to a data frame
df = pd.DataFrame(my_dictionary_of_lists).T
df.columns = ['num','ord','freq']
df.index.name = 'char_id'

#task 10 extend the data frame
#use a forloop to create a list from the data, ideally create the list pre-orded
df_sorted = df.sort_values(by = 'freq', ascending=False)
dataf1 = df_sorted.head(5)
df_sorted2 = df.sort_values(by = 'freq')
dataf2 = df_sorted2.head(5)
tempdf = pd.concat([dataf1,dataf2])
tempdf['Type'] = "L"
tempdf.loc[tempdf['freq']>5,'Type'] = "H"
df2 = tempdf.sort_values(by = 'freq', ascending=False)


    

