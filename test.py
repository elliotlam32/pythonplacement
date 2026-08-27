import string
my_dictionary_of_lists = {}
test_lines = []
def import_file(input_file):
    f = open(input_file)
    for line in f:
        test_lines.append(line)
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
print(my_dictionary_of_lists)

