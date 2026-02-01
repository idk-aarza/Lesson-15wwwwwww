#Program to eliminate repeate lines from a file
#creating the output file
outputfile= open("UpdatedFile.txt", "w")

#reading the input file
inputFile = open("Repeated.txt", "r")

#holds lines already seen
lines_seen_so_far= set()
print("Eliminating duplicate lines....")
#iterating each line in the file
for line in inputFile:
    
    #checking if line is unique
    if line not in lines_seen_so_far:
        
        #write unique lines to lines_seen_so_far
        lines_seen_so_far.add(line)
        
#closing the file
inputFile.close()
outputfile.close()