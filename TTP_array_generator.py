import os

class TTPArrayGenerator():

    def ArrangeIndices(ref):
        indices = [None] * 53
        for i in range(len(ref)):
            curr = ref[i]
            index = 0
            if curr.startswith("DV"):
                index = int(curr[2:])
                indices[index-1] = i
        return indices

    def ProcessInput(filepath=r'C:\Users\Jan\Documents\Scripts\Recipes_Sept_08'):
        if not os.path.exists(filepath):
            os.makedirs(filepath)


        ##valid_lines = ['Purge','Idle','Saturation','Sleep','DepositionMFC4Eq0','DepositionMFC2Eq0']
        with open(r'input.txt') as file:
            ## iterate through line and create a recipe file for each

            for line in file:
                separated_line = line.split(',')
                ##if(separated_line[0] != "" and separated_line[0] in valid_lines):
                if(separated_line[0] != ""):
                    step_name = separated_line[0].replace(".","_")
                    new_filename = 'Recipes_Aug_08\\'+step_name+'.ValveRecipe.txtrecipe'
                    with open(new_filename, "w") as new_file:
                        for i in range(2,53):
                            value = ''
                            if separated_line[i] == 'X':
                                value='TRUE'
                            else:
                                value='FALSE'
                            next_line = "prgValveBank.DV["+str(i-1)+"]:="+value+"\n"
                            new_file.write(next_line)

    def Create2DArray(filename):

        with open(filename) as file:
            # Read header and assign indices
            header_line = file.readline()
            header_array = header_line.split(",")
            indicies = TTPArrayGenerator.ArrangeIndices(header_array)
            final_array = []

            # Array for TwinCAT enum
            steps = []

            ## iterate through line and create a recipe file for each
            for line in file:
                separated_line = line.split(',')
                if(separated_line[0] != ""):
                    step_name = separated_line[0].replace(".","_")
                    steps.append(step_name)
                    step_array = []
                    for i in range(len(indicies)):
                        value = ''
                        if separated_line[indicies[i]] == 'X':
                            value=True
                        else:
                            value=False
                        step_array.append(value)
                    final_array.append(step_array)

        return (steps, final_array)

    def Test():
        with open(r'input_oct8.csv') as file:
            line = file.readline()
            print(line)
            print("----------------------------------")
            for line in file:
                print(line)

        saturation = ['TRUE', 'TRUE', 'TRUE', 'TRUE', 'TRUE', 'FALSE', 'TRUE', 'TRUE', 'FALSE', 'FALSE', 'TRUE', 'TRUE', 'TRUE', 'FALSE', 'TRUE', 'TRUE', 'FALSE', 'TRUE', 'TRUE', 'FALSE', 'FALSE', 'TRUE', 'TRUE', 'TRUE', 'FALSE', 'FALSE', 'FALSE', 'FALSE', 'FALSE', 'FALSE', 'FALSE', 'FALSE', 'FALSE', 'FALSE', 'FALSE', 'TRUE', 'TRUE', 'FALSE', 'TRUE', 'TRUE', 'TRUE', 'TRUE', 'TRUE', 'FALSE', 'FALSE', 'FALSE', 'TRUE', 'FALSE', 'FALSE', 'TRUE', 'TRUE', 'FALSE', 'FALSE']
        for i in range(53):
            if saturation[i]=='TRUE':
                print(i+1)

    def PrintTwinCATArray():
        #TTPArrayGenerator.ArrangeIndices()
        steps, tc_array = TTPArrayGenerator.Create2DArray(r'input_oct8.csv')
        print('Steps enum:')
        for step in steps:
            print(f'{step},')
        print("\n--------------------------------------------------------------------------------------\n")
        print('TwinCAT array:')
        for reci in tc_array:
            print(f'{reci},')
        print(f'Size of steps: {len(steps)}, size of tc_array: {len(tc_array)}')



    def GenerateTwinCATRecipes(filepath, folder, filename):
        if not os.path.exists(filepath+folder):
            os.makedirs(filepath+folder)

        with open(filename) as file:
            # Read header and assign indices
            header_line = file.readline()
            header_array = header_line.split(",")
            indicies = TTPArrayGenerator.ArrangeIndices(header_array)

            ## iterate through line and create a recipe file for each
            for line in file:
                separated_line = line.split(',')
                if(separated_line[0] != ""):
                    step_name = separated_line[0].replace(".","_")
                    new_filename = filepath+folder+'\\'+step_name+'.ValveRecipe.txtrecipe'
                    with open(new_filename, "w") as new_file:
                        for i in range(len(indicies)):
                            if separated_line[indicies[i]] == 'X':
                                value='TRUE'
                            else:
                                value='FALSE'
                            next_line = "prgValveBank.DV["+str(i+1)+"]:="+value+"\n"
                            new_file.write(next_line)

                
        

if __name__ == "__main__":
    TTPArrayGenerator.GenerateTwinCATRecipes(os.getcwd(), r'\Recipes_Oct_08', 'input_oct8.csv')
    print(f'Current directory: {os.getcwd()}')

    



