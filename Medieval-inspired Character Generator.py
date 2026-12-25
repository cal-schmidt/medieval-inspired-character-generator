from random import randint
import random
from typing import SupportsAbs
from ast import literal_eval
import pyperclip

# This version includes child-only (0 to 25) generation, as well as equal gender assignment and systematic aristocracy.
choice="help"

injection_activated=False
injections=[]
autocopy=False
autosave=False
save_directory=""
settings={
    "age":[],
    "status":"",
    "gender":"",
    "origin":""
}
deathenabled=False
forcedeath=False


## Functions


def a_or_an(letter:str):
    vowels=["a","e","i","o","u"]
    letter=letter.lower()
    if letter in vowels:
        return "an"
    return "a"


def set_injections():
    # no arguments, returns mother and father codes
    mcode=input("Input the mother's code: ")
    print("")
    fcode=input("Input the father's code: ")
    mcode=literal_eval(mcode)
    fcode=literal_eval(fcode)
    return [mcode, fcode]
def max_of(a,b):
    if a>b:
        return a
    else:
        return b
def min_of(a,b):
    if a<b:
        return a
    else:
        return b

## Main Loop
while True:
    is_dead=False
    ### Command Analysis

    if choice!="":
        commands=choice.split()
        if commands[0]=="inject":
            if commands[1]=="code":
                injection_activated=True
                injections=set_injections()
                mom=injections[0]
                dad=injections[1]
                print("")
                print("Codes injected.")
                print("")
                print("Mother:",mom["Basic Info"]["Name"],mom["Basic Info"]["Surname"]+", age",mom["Basic Info"]["Age"])
                print("Father:",dad["Basic Info"]["Name"],dad["Basic Info"]["Surname"]+", age",dad["Basic Info"]["Age"])
        elif commands[0]=="disable":
            if commands[1]=="inject":
                injection_activated=False
                injections=[]
                print("")
                print("Injections disabled.")
            elif commands[1]=="copy":
                autocopy=False
                print("")
                print("Automatic copying disabled.")
            elif commands[1]=="save":
                autosave=False
                save_directory=""
                print("")
                print("Automatic saving disabled.")
            elif commands[1]=="death":
                deathenabled=False
                forcedeath=False
                print("")
                print("Death disabled.")
        elif commands[0]=="help":
            print("")
            print("---- List of Commands ----")
            print("")
            print("(no command): generates a character")
            print("")
            print("inject code: input the code of a mother and father to affect the genes of the next generated characters")
            print("")
            print("enable death: enables the possibility that the character dies")
            print("force death: ensures that the character dies")
            print("")
            print("auto copy: enables automatic copying")
            print("auto save: enables automatic saving as .txt file")
            print("")
            print("set save: sets a new directory for automatic saving")
            print("set age to (integer): sets a given age")
            print("set age range (min integer) (max integer): restricts age to a given range")
            print("set gender (M/F): sets a given gender")
            print("")
            print("reset all: resets all possibilities")
            print("reset age: resets age possibilities")
            print("reset gender: resets gender possibilities")
            print("")
            print("disable inject: disables code injections (genes are no longer affected by previously inputed codes)")
            print("disable copy: disables automatic copying")
            print("disable save: disables automatic saving as .txt file")
            print("disable death: disables the possibility that the character dies")
            print("")
            print("help: displays the list of commands")
        elif commands[0]=="auto":
            if commands[1]=="copy":
                autocopy=True
                print("")
                print("Automatic copying activated.")
            elif commands[1]=="save":
                autosave=True
                print("")
                save_directory=input("Input directory path: ")
                save_directory = save_directory.replace("\\", "\\\\")
                print("")
                print("Automatic saving activated.")
                print("Files will be saved at",save_directory)
        elif commands[0]=="set":
            if commands[1]=="save":
                print("")
                save_directory=input("Input directory path: ")
                save_directory = save_directory.replace("\\", "\\\\")
                print("")
                print("Files will now be saved at",save_directory)
            elif commands[1]=="age":
                if commands[2]=="to":
                    settings["age"]=[int(commands[3]),int(commands[3])]
                    print("")
                    print("Age set to", settings["age"][0])
                elif commands[2]=="range":
                    settings["age"]=[int(commands[3]),int(commands[4])]
                    print("")
                    print("Age range set to", settings["age"][0],"-",settings["age"][1])
            elif commands[1]=="gender":
                settings["gender"]=commands[2]
                print("")
                print("Gender set to", settings["gender"])
            elif commands[1]=="status":
                settings["status"]=""
                for i in range(2,len(commands)):
                    settings["status"]+=commands[i]+" "
                settings["status"]=settings["status"].rstrip()
                print("")
                print("Status set to", settings["status"])
            elif commands[1]=="origin":
                settings["origin"]=commands[2]
                print("")
                print("Origin set to", settings["origin"])
        elif commands[0]=="enable":
            if commands[1]=="death":
                deathenabled=True
                forcedeath=False
                print("")
                print("Death enabled.")
        elif commands[0]=="reset":
            if commands[1]=="age":
                settings["age"]=""
            elif commands[1]=="gender":
                settings["gender"]=""
            elif commands[1]=="status":
                settings["status"]=""
            elif commands[1]=="origin":
                settings["origin"]=""
            elif commands[1]=="all":
                for setting in settings:
                    settings[setting]=""
        elif commands[0]=="force":
            if commands[1]=="death":
                deathenabled=True
                forcedeath=True
    else:
        

        ### Setting Stuff Up

        character_code={
            "Basic Info":{},
            "Stats":{
                "Skills":{},
                "Physical":{},
                "Mental":{},
                "Cognitive":{},
                "Issues":{}
            },
            "Appearance":{},
            "Clothing":{},
            "Habits":{},
            "Tastes":{},
            "Goals":{},
            "Fantasies":[],
            "Fighting Style":{},
            "Backstory":{},
            "Routine":{},
            "Fears":{},
            "Insecurities":{},
            "Values":[],
            "Needs":[],
            "Self-Image":{}
        }

        ## STATS
        def rand():
            a=randint(1,100)
            if a < 40:
                b=2
            elif a < 60:
                b=1
            elif a<80:
                b=3
            elif a<90:
                b=0
            else:
                b=4
            return b

        if not injection_activated:
            age=randint(0, 70)
        else:
            age_mother=mom["Basic Info"]["Age"]
            age_father=dad["Basic Info"]["Age"]
            x=(1,10)
            if age_mother>=17 and age_father>=17:
                if x==1:
                    amax=min_of(age_father-14,age_mother-12)
                else:
                    amax=min_of(age_father-17,age_mother-17)
            else:
                amax=min_of(age_father-14,age_mother-12)
            x=(1,10)
            if x==1:
                amin=min_of(age_father-60,age_mother-50)
            else:
                amin=min_of(age_father-60,age_mother-40)
            if amin<0:
                amin=0
            age=randint(amin, amax)
        if settings["age"]!=[]:
            age=randint(settings["age"][0],settings["age"][1])




        ## Taking into account death


        if deathenabled:
            # Determining death
            x=randint(1,100)
            if x<=30:
                is_dead=True
            else:
                is_dead=False
            if forcedeath:
                is_dead=True
            # Determining age of death
            if is_dead:
                death_percentages=[
                    [0,0],
                    [2,36],
                    [10,10],
                    [17,2],
                    [25,6],
                    [35,8],
                    [50,13],
                    [70,21]
                ]
                
                def establish_total():
                    total=0
                    for duo in death_percentages:
                        total+=duo[1]
                        if age<=duo[0]:
                            return total
                    return total
                
                total=establish_total()

                if total!=0:
                    x = randint(1, total)
                else:
                    x=1
                cumulative = 0

                for i in range(len(death_percentages)):
                    cumulative += death_percentages[i][1]
                    if x <= cumulative:
                        lower = 0 if i == 0 else death_percentages[i-1][0] + 1
                        upper = death_percentages[i][0]
                        death_age = randint(lower, upper)
                        break
                
                current_age=age
                age=death_age
                deathyear=1100-current_age+age


        ## End of death computation


        if age>16:
            m = ["He", "he", "his", "His", "him","man","M"]
            f = ["She", "she", "her", "Her", "her","woman","F"]
        else:
            m = ["He", "he", "his", "His", "him","boy","M"]
            f = ["She", "she", "her", "Her", "her","girl","F"]
        gender = randint(0, 100)
        if gender<50:
            gender=m
        else:
            gender=f
        if settings["gender"]=="M":
            gender=m
        elif settings["gender"]=="F":
            gender=f
        Geno = gender[0]
        geno = gender[1]


        ## Names
        male_names = [
                "Abel", "Adam", "Adrian", "Albert", "Alexander", "Alfred", "Alvin", "Ambrose", "Anders", "Andrew",
                "Angus", "Ansel", "Anthony", "Archibald", "Arnold", "Arthur", "August", "Baldwin", "Barnaby", "Bartholomew",
                "Benedict", "Bertram", "Bernard", "Bjorn", "Blair", "Bo", "Boris", "Bradley", "Brandon", "Brian",
                "Bryce", "Caleb", "Calvin", "Carl", "Carlo", "Charles", "Christian", "Christopher", "Clarence", "Claude",
                "Clement", "Clifford", "Conrad", "Cornelius", "Crispin", "Daniel", "David", "Dennis", "Derek", "Desmond",
                "Diego", "Dominic", "Donald", "Douglas", "Duncan", "Edgar", "Edmund", "Edward", "Edwin", "Eirik",
                "Elijah", "Emil", "Emmanuel", "Enoch", "Eric", "Erik", "Ernest", "Ethan", "Eugene", "Fabian",
                "Felix", "Ferdinand", "Francis", "François", "Frank", "Frederick", "Friedrich", "Gabriel", "Geoffrey", "George",
                "Gerald", "Gideon", "Gilbert", "Giles", "Glen", "Gottlieb", "Graham", "Gregor", "Griffin", "Guillaume",
                "Gustav", "Harold", "Hector", "Henry", "Herbert", "Hugh", "Hugo", "Iain", "Isaac", "Isidore",
                "Jack", "Jacob", "James", "Jasper", "Johan", "John", "Jonathan", "Joseph", "Julian", "Karl",
                "Kenneth", "Knut", "Laurence", "Lawrence", "Leif", "Leo", "Leon", "Leonard", "Louis", "Lucien",
                "Ludwig", "Malcolm", "Marcus", "Marcel", "Marcellus", "Martin", "Matthias", "Matthew", "Maurice", "Maximilian",
                "Michael", "Miles", "Nicolas", "Nils", "Noah", "Norman", "Oliver", "Oscar", "Owen", "Pascal",
                "Patrick", "Paul", "Percival", "Peter", "Philip", "Quentin", "Ralph", "Raphael", "Raymond", "Reinhard",
                "Richard", "Robert", "Roger", "Roland", "Rudolph", "Samuel", "Sebastian", "Simon", "Soren", "Stephen",
                "Stuart", "Sylvester", "Theodore", "Thomas", "Thorfinn", "Timothy", "Tristan", "Ulric", "Ulysses", "Valentin",
                "Victor", "Vincent", "Walter", "Warren", "William", "Wolfgang", "Xavier", "Yves", "Zachary", "Alaric",
                "Alphonse", "Ambrosius", "Anatole", "Armand", "Arne", "Arnulf", "Auden", "Baldric", "Bastien", "Berengar",
                "Bernd", "Bjørn", "Blaise", "Bonaventure", "Brendan", "Brice", "Broderick", "Cadoc", "Caius", "Camille",
                "Carloman", "Carmine", "Cecil", "Celestin", "Cedric", "Chauncey", "Christophe", "Claudius", "Clovis", "Colin",
                "Constantin", "Corentin", "Cormac", "Cuthbert", "Dahl", "Damien", "Darian", "Darnell", "Daryl", "Delmar",
                "Dimitri", "Dion", "Dominique", "Donal", "Dorian", "Dudley", "Duncan", "Edouard", "Edric", "Einar",
                "Elric", "Emery", "Engelbert", "Erhard", "Erland", "Esaias", "Ethelred", "Ewan", "Fabre", "Falk",
                "Faramund", "Fergus", "Fernand", "Fintan", "Florian", "Florin", "Franz", "Frederic", "Friedrich", "Gaspard",
                "Gawain", "Geir", "Georges", "Gervais", "Gideon", "Gil", "Giles", "Godfrey", "Gottfried", "Grégoire",
                "Gustave", "Hadrian", "Halvard", "Hamish", "Hannibal", "Hans", "Harald", "Harvey", "Heinrich", "Henning",
                "Hermes", "Hjalmar", "Horace", "Hugo", "Hugh", "Ignace", "Ingemar", "Innocent", "Ivar", "Jacques",
                "Jarl", "Jean", "Jens", "Joachim", "Jocelyn", "Johan", "Johann", "Jonas", "Jørgen", "Julius",
                "Justin", "Kasper", "Kilian", "Kristian", "Lancelot", "Lars", "Laurent", "Leander", "Léon", "Lionel",
                "Loïc", "Lorenz", "Louis", "Luc", "Lucien", "Ludger", "Ludwig", "Magnus", "Malachy", "Manfred",
                "Manuel", "Marc", "Marcel", "Marceau", "Marin", "Mathieu", "Matthias", "Maurice", "Maxence", "Maximilian",
                "Melchior", "Michel", "Mikael", "Milo", "Nathanael", "Niels", "Noel", "Olivier", "Oskar", "Oswald",
                "Ottomar", "Pascal", "Patrice", "Patrick", "Peregrine", "Perceval", "Philippe", "Pierre", "Quentin", "Ragnar",
                "Raoul", "Raymond", "René", "Reynard", "Richard", "Robert", "Rodolphe", "Roland", "Rudolf", "Rufus",
                "Saint-Clair", "Sébastien", "Severin", "Sigurd", "Silas", "Simon", "Soren", "Stanislas", "Stephen", "Stuart",
                "Sverre", "Sylvain", "Tobias", "Tristan", "Ulrich", "Valentin", "Victor", "Vincent", "Virgil", "Waldemar",
                "Walther", "Walter", "Wilfred", "William", "Wolfgang", "Xavier", "Yann", "Yves", "Zacharie", "Zeno",
                "Abner", "Achilles", "Adalbert", "Aengus", "Agathon", "Ailred", "Aksel", "Alban", "Albin", "Aldric",
                "Alois", "Alwin", "Amias", "Anselm", "Ansgar", "Antoine", "Aristide", "Aristotle", "Arvid", "Athanasius",
                "Aubrey", "Augustin", "Aurel", "Baldwin", "Baron", "Bastien", "Benedetto", "Benno", "Bertrand", "Bjarne",
                "Bonaventure", "Branimir", "Brice", "Bryan", "Cadwalader", "Cael", "Calder", "Cameron", "Caoimhín", "Carel",
                "Carlo", "Carmelo", "Cassius", "Cecil", "Cédric", "Celyn", "Chadwick", "Chauncey", "Christiaan", "Ciarán",
                "Clarence", "Claudius", "Clément", "Clovis", "Colin", "Conan", "Conrad", "Constantin", "Cormac", "Cyrille",
                "Dagobert", "Daire", "Damien", "Darius", "Darnell", "Daryl", "Delmar", "Demetrius", "Denis", "Derek",
                "Desiderius", "Diego", "Dominic", "Donat", "Donovan", "Dorian", "Dudley", "Edgar", "Edmund", "Edouard",
                "Edward", "Edwin", "Egil", "Einar", "Elbert", "Elias", "Elijah", "Elric", "Emile", "Emmanuel",
                "Engelbert", "Erhard", "Erik", "Erland", "Ernest", "Esaias", "Esmond", "Ethelred", "Eugène", "Eustace",
                "Everard", "Fabien", "Fabian", "Falk", "Faramund", "Fergus", "Fernand", "Fidelius", "Fintan", "Florian",
                "Florin", "Francis", "François", "Franz", "Frederic", "Frederick", "Friedrich", "Gaspard", "Geir", "Geoffrey",
                "George", "Georges", "Gerald", "Gervais", "Gideon", "Gilbert", "Giles", "Godfrey", "Gottfried", "Grégoire",
                "Gregor", "Guillaume", "Gustav", "Gustave", "Hadrian", "Halvard", "Hamish", "Hannibal", "Hans", "Harald",
                "Harvey", "Heinrich", "Henning", "Henry", "Herbert", "Hector", "Hugh", "Hugo", "Ignace", "Ivar",
                "Ignatius", "Ivo", "Jacques", "Jarl", "Jean", "Jens", "Joachim", "Jocelyn", "Johan", "Johann",
                "Jonas", "Jørgen", "Julius", "Justin", "Kasper", "Kilian", "Kristian", "Lancelot", "Lars", "Laurent",
                "Leander", "Léon", "Leonard", "Lionel", "Loïc", "Lorenz", "Louis", "Luc", "Lucien", "Ludger", "Ludwig",
                "Magnus", "Malcolm", "Malachy", "Manfred", "Manuel", "Marc", "Marcel", "Marceau", "Marin", "Mathieu",
                "Matthias", "Maurice", "Maxence", "Maximilian", "Melchior", "Michel", "Mikael", "Milo", "Nathanael", "Niels",
                "Noel", "Nicolas", "Olivier", "Oskar", "Oswald", "Ottomar", "Pascal", "Patrice", "Patrick", "Peregrine",
                "Perceval",
                "Philippe", "Pierre", "Quentin", "Ragnar", "Raoul", "Raymond", "René", "Reynard", "Richard", "Robert",
                "Rodolphe", "Roland", "Rudolf", "Rufus", "Saint-Clair", "Sébastien", "Severin", "Sigurd", "Silas", "Simon",
                "Soren", "Stanislas", "Stephen", "Stuart", "Sverre", "Sylvain", "Tobias", "Tristan", "Ulrich", "Ulysses",
                "Valentin", "Victor", "Vincent", "Virgil", "Waldemar", "Walther", "Walter", "Wilfred", "William", "Wolfgang",
                "Xavier", "Yann", "Yves", "Zacharie", "Zeno"
            ]
        female_names = [
        "Abigail","Adelaide","Agatha","Agnes","Aileen","Aislinn","Alberta","Alexandra","Alice","Alison",
        "Alma","Amabel","Amelia","Anastasia","Anna","Annabel","Anne","Anneliese","Antoinette","Arabella",
        "Ariadne","Astrid","Audrey","Aurelia","Beatrice","Beatrix","Belinda","Bernadette","Bess","Blanche",
        "Bridget","Brigid","Camille","Cecilia","Cecily","Celeste","Celestine","Celia","Charlotte","Christabel",
        "Christine","Claire","Clara","Claudia","Colette","Constance","Cora","Corinne","Catherine","Cathleen",
        "Caroline","Carolina","Dahlia","Damaris","Daphne","Daria","Deborah","Diana","Diane","Dolores",
        "Donna","Dorcas","Dorothea","Edith","Edna","Eileen","Eleanora","Eleanor","Eliza","Elizabeth",
        "Ella","Eloise","Elsa","Elsie","Emilia","Emilie","Emma","Estelle","Esther","Ethel",
        "Eudora","Eugenie","Eva","Evangeline","Felicity","Fernanda","Fiona","Florence","Flora","Frances",
        "Francesca","Gabrielle","Genevieve","Georgiana","Georgina","Gisela","Giselle","Gwendolyn","Hannah","Harriet",
        "Hedwig","Helena","Helene","Hilda","Honora","Imogen","Ingrid","Isabella","Isabelle","Ivy",
        "Jacqueline","Jane","Janet","Jocelyn","Josephine","Judith","Julia","Juliana","Juliette","Justine",
        "Katherine","Kathleen","Katrina","Kirsten","Kristin","Laura","Laure","Laurence","Lavinia","Leah",
        "Lenore","Lilian","Lillian","Lillie","Lina","Linnea","Liora","Louisa","Louise","Lucia",
        "Lucie","Lucille","Madeleine","Magdalena","Maire","Mairead","Margaret","Marguerite","Maria","Marianne",
        "Marie","Marina","Marion","Martha","Marthe","Matilda","Mathilde","Maureen","Mavis","Melisande",
        "Melissa","Mercy","Mirabelle","Miranda","Molly","Monique","Muriel","Nadia","Nancy","Nathalie",
        "Neve","Nicole","Nora","Norah","Octavia","Odette","Olivia","Oona","Ophelia","Pauline",
        "Philippa","Philippine","Priscilla","Rachel","Rebecca","Renata","Rhiannon","Rita","Rosalind","Rosalie",
        "Rose","Rosette","Ruth","Sabine","Salome","Samantha","Sandra","Sara","Sarah","Selma",
        "Seraphine","Sibyl","Signe","Silvia","Simone","Sinead","Sophia","Sophie","Stella","Susan",
        "Suzanne","Sylvia","Sylvie","Tamara","Theodora","Theresa","Valerie","Vanessa","Vera","Veronica",
        "Victoria","Viola","Vivian","Yvette","Yvonne","Zara","Abella","Adeline","Adrienne","Agnes",
        "Aine","Alba","Alessandra","Alfhild","Aliénor","Alina","Alis","Allegra","Amalie","Amelina",
        "Anastasie","Anette","Angeline","Anita","Annika","Anthea","Apolline","Arabella","Arden","Arianne",
        "Arna","Artemisia","Aurelie","Aveline","Beata","Bernice","Berta","Blenda","Branna","Briony",
        "Bronwyn","Cairistiona","Camilla","Candice","Capucine","Carina","Carlotta","Carmela","Carmelina","Caroline",
        "Casilda","Cecile","Célestine","Celina","Cerys","Charlene","Charlotte","Christa","Christiane","Clémence",
        "Clotilde","Conchita","Constance","Cora","Coralie","Cosette","Dahlia","Dagmar","Damaris","Danica",
        "Daniella","Daphne","Daria","Deirdre","Delphine","Diana","Diane","Dominique","Dorothee","Dorothy",
        "Edel","Edeline","Edith","Edna","Eglantine","Elena","Elin","Elina","Elisa","Elisabeth",
        "Elise","Ella","Ellen","Eloisa","Eloise","Elsa","Elsie","Emelie","Emilia","Emilie",
        "Emma","Emmanuelle","Erica","Erika","Ernestine","Estelle","Esther","Ethel","Eudora","Eugenie",
        "Eulalie","Eva","Evangeline","Fabrizia","Felicitas","Felicity","Fernanda","Fianna","Fiona","Flavia",
        "Florence","Flora","Françoise","Frances","Francesca","Frederica","Gabriela","Gabrielle","Gerta","Gertrude",
        "Gisela","Giselle","Grania","Greta","Guinevere","Gwendolen","Gwendolyn","Hanna","Hannelore","Harriet",
        "Hedda","Hedwig","Helena","Helene","Heloise","Henriette","Hilda","Honora","Ingrid","Isabeau",
        "Isabella","Isabelle","Ivana","Jacqueline","Jana","Jane","Janet","Jean","Jeanne","Jocelyn",
        "Josephine","Joy","Judith","Julia","Juliana","Juliette","Justine","Karin","Katrina","Kirsten",
        "Klara","Kristin","Laura","Laure","Lavinia","Lea","Leah","Leila","Lenore","Leonore",
        "Liesel","Lilian","Liliane","Lillie","Lina","Linda","Linnea","Lisa","Lise","Livia",
        "Lois","Lorena","Loretta","Lorraine","Louisa","Louise","Lucia","Lucie","Lucille","Lucretia",
        "Ludmila","Luisa","Luna","Madeleine","Magdalena","Maia","Maire","Mairead","Malvina","Marcella",
        "Margaret","Marguerite","Maria","Marianne","Marie","Marina","Marion","Martha","Marthe","Mathilde",
        "Matilda","Maureen","Melisande","Melissa","Mercy","Mireille","Mirabelle","Miranda","Molly","Monica",
        "Monique","Muriel","Nadia","Naomi","Nancy","Natalia","Nathalie","Neve","Nicole","Nora",
        "Norah","Octavia","Odette","Olga","Olivia","Oona","Ophelia","Pamela","Patricia","Pauline",
        "Philippa","Philippine","Priscilla","Rachel","Rebecca","Renata","Rhiannon","Rita","Rosalind","Rosalie",
        "Rose","Rosette","Roxanne","Ruth","Sabine","Salome","Samantha","Sandra","Sara","Sarah",
        "Selma","Seraphine","Sibyl","Signe","Silvia","Simone","Sinead","Sophia","Sophie","Stella",
        "Susanna","Susan","Suzanne","Sylvia","Sylvie","Tamara","Tatiana","Theodora","Theresa","Valerie",
        "Vanessa","Vera","Veronica","Victoria","Viola","Vivian","Yvette","Yvonne","Zara","Zoé"
        ]
        surnames = [
            "Smith", "Taylor", "Brown", "Johnson", "Williams", "Jones", "Davis", "Miller", "Wilson", "Moore",
            "Clark", "Hall", "Allen", "Young", "King", "Wright", "Scott", "Green", "Adams", "Baker",
            "Carter", "Turner", "Hill", "Ward", "Wood", "Cook", "Cooper", "Morgan", "Bell", "Reed",
            "Bailey", "Kelly", "Parker", "Price", "Gray", "Russell", "Ross", "Hughes", "Butler", "Barnes",
            "Foster", "Knight", "Stone", "Henderson", "Webb", "Chapman", "Lawrence", "Marsh", "Holmes", "Page",
            "Palmer", "Mason", "Fisher", "Hunter", "Spencer", "Barber", "Fuller", "Potter", "Shepherd", "Gardner",
            "Walker", "Shaw", "Cooke", "Archer", "Chandler", "Tanner", "Wheeler", "Skinner", "Collier", "Slater",
            "Carpenter", "Bishop", "Glover", "Hooper", "Piper", "Saddler", "Stringer", "Thatcher", "Webster", "Sutton",
            "Abbott", "Abel", "Bennett", "Chapman", "Harris", "Hardy", "Holt", "Howe", "Ingram", "Kemp",
            "Lloyd", "Long", "Nash", "Norton", "Osborne", "Payne", "Perry", "Saunders", "Sharp", "Short",
            "Sims", "Tucker", "Tyler", "Underwood", "Vaughan", "Walsh", "Warner", "Watts", "Wells", "West",
            "Whitfield", "Winter", "Woods", "Yates", "Abbey", "Barton", "Baxter", "Beard", "Beck", "Booth",
            "Bradshaw", "Brooks", "Buckley", "Bull", "Burke", "Burrows", "Cobb", "Crawford", "Cross", "Curtis",
            "Dalton", "Dixon", "Dobson", "Drake", "Easton", "Eaton", "Edwards", "Elliott", "Evans", "Field",
            "Finch", "Fleming", "Ford", "Francis", "Freeman", "Fry", "Gale", "Gibbs", "Gilbert", "Goddard",
            "Gould", "Grant", "Griffiths", "Hale", "Hammond", "Harding", "Harper", "Hart", "Hawkins", "Hayward",
            "Herbert", "Hewitt", "Hobbs", "Holden", "Horton", "Howell", "Hunt", "Jarvis", "Jefferson", "Jennings",
            "Kent", "Kerr", "Lane", "Larkin", "Lawson", "Leach", "Lowe", "Lucas", "Manning", "Marks",
            "May", "Mercer", "Middleton", "Miles", "Morris", "Morton", "Murray", "Newman", "Norman", "Norris",
            "North", "Nuttall", "Owen", "Parsons", "Pearce", "Peters", "Phelps", "Pratt", "Randall", "Ray",
            "Reeve", "Richards", "Riley", "Roberts", "Rowe", "Sanders", "Sargent", "Savage", "Searle", "Sewell",
            "Smart", "Snow", "Stephens", "Stevens", "Stewart", "Stokes", "Strange", "Stubbs", "Sykes", "Talbot",
            "Thornton", "Townsend", "Vincent", "Wade", "Walton", "Wardle", "Warren", "Watkins", "Webster", "Wilkinson",
            "Wylie", "York", "Andersen", "Andersson", "Andresen", "Berg", "Bergman", "Bergstrom", "Bjornsson", "Blom",
            "Christensen", "Christiansen", "Dahl", "Dahlstrom", "Eckholm", "Eklund", "Engstrom", "Eriksen", "Eriksson", "Eskildsen",
            "Falk", "Fransson", "Fredriksen", "Gabrielsson", "Gunnarsson", "Gustafsson", "Halvorsen", "Hansen", "Haraldsson", "Henriksen",
            "Holm", "Holmgren", "Ibsen", "Isaksen", "Jacobsen", "Jakobsson", "Jensen", "Johannessen", "Johansson", "Johnsen",
            "Jonassen", "Jonsson", "Karlsen", "Karlsson", "Kjeldsen", "Knudsen", "Kristensen", "Kristiansen", "Larsson", "Lauritsen",
            "Lind", "Lindberg", "Lindgren", "Lindstrom", "Lund", "Lundberg", "Lundgren", "Lundstrom", "Magnussen", "Malmberg",
            "Mathisen", "Mattsson", "Mikkelsen", "Mortensen", "Madsen", "Nielsen", "Nilsson", "Nordberg", "Nyberg", "Nyholm",
            "Nystrom", "Olausson", "Olofsson", "Olsson", "Olsen", "Pedersen", "Peterson", "Petersen", "Pettersson", "Rasmussen",
            "Sandberg", "Sandstrom", "Sivertsen", "Skov", "Solberg", "Soderberg", "Soderstrom", "Stahl", "Strand", "Strindberg",
            "Sundberg", "Sundstrom", "Svensson", "Svendsen", "Torp", "Tornberg", "Vik", "Vinter", "Wahlberg", "Wikstrom",
            "Anderson", "MacDonald", "MacDougall", "MacLeod", "MacGregor", "MacIntyre", "MacKenzie", "MacMillan", "MacPherson", "MacRae",
            "Cameron", "Campbell", "Clarkson", "Craig", "Douglas", "Duncan", "Ferguson", "Fraser", "Gordon", "Graham",
            "Grant", "Gunn", "Hamilton", "Innes", "Keith", "Kennedy", "Kerr", "Lamont", "Leslie", "Livingston",
            "Lindsay", "Logan", "Lyon", "Muir", "Munro", "Murray", "Napier", "Ogden", "Paterson", "Reid",
            "Robertson", "Ross", "Scott", "Shaw", "Sinclair", "Stewart", "Sutherland", "Urquhart", "Wallace", "Watson",
            "Andrews", "Barry", "Boyle", "Brady", "Brennan", "Burke", "Byrne", "Callaghan", "Carroll", "Casey",
            "Clancy", "Collins", "Connell", "Connelly", "Conway", "Corrigan", "Costello", "Cronin", "Crowley", "Cullen",
            "Daly", "Dempsey", "Dillon", "Doherty", "Donovan", "Doran", "Dowd", "Doyle", "Duffy", "Dunne",
            "Farrell", "Fitzgerald", "Fitzpatrick", "Flanagan", "Fleming", "Flynn", "Foley", "Gallagher", "Gibbons", "Grady",
            "Hagan", "Hanlon", "Hannon", "Healy", "Higgins", "Hogan", "Keane", "Kearney", "Keating", "Kelleher",
            "Kennedy", "Kenny", "Kilmartin", "Larkin", "Lennon", "Lynch", "Maher", "Malone", "Manning", "Mara",
            "Moran", "Murphy", "Nolan", "O'Brien", "O'Connor", "O'Donnell", "O'Grady", "O'Kelly", "O'Malley", "O'Neill",
            "O'Reilly", "O'Rourke", "O'Shea", "Power", "Quinn", "Rafferty", "Reilly", "Ryan", "Shea", "Sheehan",
            "Sheridan", "Sweeney", "Tierney", "Walsh", "White", "Barry", "Beaumont", "Beaulieu", "Beaumont", "Bernard",
            "Blanc", "Bonnet", "Charpentier", "Chevalier", "Clément", "Collet", "Colin", "Cousin", "David", "Denis",
            "Dubois", "Duchamp", "Dufresne", "Dumont", "Dupont", "Durand", "Fabre", "Faure", "Favier", "Fontaine",
            "Forestier", "Fortin", "Fournier", "Francois", "Gagnon", "Gaillard", "Garcia", "Garnier", "Gauthier", "Gérard",
            "Girard", "Godin", "Granger", "Guérin", "Guichard", "Guillaume", "Guyot", "Henry", "Jacques", "Jacquet",
            "Joly", "Joubert", "Julien", "Lambert", "Langlois", "Lapointe", "Laroche", "Laurent", "Leblanc", "Leclerc",
            "Leclercq", "Lefebvre", "Legros", "Lejeune", "Lemaire", "Lemoine", "Leroux", "Levesque", "Lopez", "Lucas",
            "Marchand", "Marie", "Martel", "Martin", "Masson", "Mathieu", "Mercier", "Monet", "Moreau", "Morin",
            "Moulin", "Noel", "Olivier", "Page", "Paris", "Parmentier", "Pascal", "Pelletier", "Perrot", "Petit",
            "Picard", "Pierre", "Poirier", "Renaud", "Renard", "Rey", "Richard", "Riviere", "Robert", "Robin",
            "Roche", "Roger", "Rousseau", "Roy", "Savary", "Simon", "Tessier", "Thomas", "Toussaint", "Valentin",
            "Verdier", "Vincent", "Voisin", "Abadie", "Armand", "Barbier", "Barre", "Barreau", "Barthelemy", "Basset",
            "Beaulieu", "Benoit", "Berger", "Besnard", "Blanchard", "Bonneau", "Boucher", "Boudet", "Bourgeois", "Brun",
            "Bruneau", "Brunet", "Carre", "Caron", "Chapuis", "Charrier", "Chauvin", "Claudel", "Clément", "Cloutier",
            "Comte", "Constant", "Cornu", "Cottin", "Da Silva", "Dasilva", "De Luca", "Descamps", "Deschamps", "Desrosiers",
            "Devaux", "Didier", "Dominique", "Dupuis", "Durant", "Fabien", "Favre", "Ferreira", "Ferrier", "Fontenot",
            "François", "Frere", "Froment", "Gaetan", "Germain", "Gouin", "Grenier", "Guibert", "Guignard", "Guillot",
            "Gros", "Guibert", "Hebert", "Imbert", "Jourdain", "Labbe", "Lacroix", "Lagarde", "Lamoureux", "Lang",
            "Lapierre", "Latour", "Launay", "Lebrun", "Leclair", "Leduc", "Lefort", "Legendre", "Leroy", "Letourneau",
            "Maillet", "Maillard", "Marchal", "Marechal", "Marin", "Maurice", "Menard", "Michaud", "Michel", "Millet",
            "Mondal", "Mondor", "Monet", "Montagne", "Morel", "Morisset", "Navarro", "Normand", "Paul", "Peltier",
            "Perrault", "Philippe", "Picot", "Pineau", "Pons", "Pottier", "Provost", "Quentin", "Ramos", "Raymond",
            "Regnier", "Renault", "Ricard", "Rolland", "Royer", "Samson", "Seguin", "Texier", "Thevenet", "Trudeau",
            "Turcotte", "Vallee", "Varin", "Vasseur", "Vidal", "Villard", "Vivier", "Yves",  "Atherton","Ainsworth","Brierley","Chorlton","Eccleston","Fallowfield","Hesketh","Pendlebury","Radcliffe","Tonge",
            "Whittaker","Ashcroft","Bramwell","Crook","Duckworth","Entwistle","Haslam","Isherwood","Kershaw","Lomax",
            "Mather","Nuttall","Orrell","Pilkington","Ramsbottom","Schofield","Tattersall","Unsworth","Worsley","Yarwood",
            "Albinson","Brocklehurst","Cartwright","Dearden","Featherstone","Gaskell","Heywood","Kenyon","Livesey","Milner",
            "Ogden","Platt","Royle","Stott","Thorley","Warburton","Ashworth","Birtwistle","Clough","Duckinfield",
            "Eddleston","Fairhurst","Grimshaw","Horrocks","Kenwright","Latchford","Marsden","Newsham","Ormesby","Peel",
            "Quarmby","Rawsthorne","Shawcross","Threlfall","Underhill","Vernon","Whittle","Yateson","Ahlberg","Backman",
            "Björk","Ekström","Granholm","Håkansson","Jönsson","Kindberg","Löfgren","Molander","Norrman","Östlund",
            "Pihl","Qvist","Rosenberg","Ström","Törnqvist","Ulfsson","Vestergaard","Westman","Åkesson","Öhman",
            "Bang","Bruun","Damgaard","Ebbesen","Fog","Grøndahl","Hald","Illum","Juul","Klitgaard",
            "Leth","Mørch","Nørgaard","Overgaard","Pontoppidan","Quist","Ravn","Skytte","Tang","Uggerhøj",
            "Vang","Westergaard","Aagaard","Bjerre","Degn","Funch","Haastrup","Ipsen","Kirkeby","Laursen",
            "Malling","Nissen","Ohrt","Ploug","Riber","Steen","Thygesen","Ulriksen","Voigt","Winther",
            "Broch","Furuholm","Grønvold","Haugan","Kolsrud","Lien","Moen","Nordli","Opheim","Presthus",
            "Rusten","Skaalvik","Tveit","Ulvestad","Viknes","Wangen","Aarseth","Bjørndal","Fjeld","Gran",
            "Haugen","Kittelsen","Langseth","Myhre","Naess","Omdahl","Rognan","Sivert","Thoresen","Wahl",
            "Abernethy","Balmer","Craigie","Dalrymple","Ewing","Farquhar","Gillespie","Haldane","Irving","Jamieson",
            "Kelso","Laidlaw","Melrose","Nisbet","Ormiston","Pringle","Renwick","Smillie","Tait","Urquhart",
            "Veitch","Wemyss","Youngson","Anstruther","Boswell","Colquhoun","Drever","Findlay","Gilmour","Home",
            "Inglis","Kinnear","Leask","Moncrieff","Norval","Pettigrew","Rintoul","Somerville","Thom","Whitelaw",
            "Aherne","Brannigan","Colgan","Devlin","Ennis","Farren","Gillan","Hession","Irwin","Jennings",
            "Keogh","Lawlor","MacMahon","Neary","O'Hara","Phelan","Quigley","Rourke","Scanlon","Tiernan",
            "Uí Bhraonáin","Vaughan","Whelan","Acton","Beirne","Cahill","Doolan","Eustace","Farrelly","Grealish",
            "Hanrahan","Ivers","Joyce","Kinsella","Loughran","McEvoy","Naughton","O'Byrne","Prior","Rafter",
            "Sheerin","Treacy","Ua Cléirigh","Varley","Ward","Wynne","Allard","Bailly","Chapelot","Delorme",
            "Esnault","Flament","Garrigue","Houot","Jourdan","Kerjean","Lafitte","Moulinet","Noirot","Orsini",
            "Pommier","Querrec","Rougier","Serre","Tardieu","Urvois","Verrier","Watrin","Yvard","Zeller",
            "Ancel","Briand","Chapuisat","Deniau","Etienne","Fourcade","Grosjean","Houdin","Journet","Laborde",
            "Mailhot","Nogaret","Paré","Quillot","Ravot","Savin","Tissot","Vian","Walle","Zannier",
            "Bastide","Cazeneuve","Doucet","Escande","Floret","Goujon","Hervouet","Jeannin","Lagrange","Martinet",
            "Nogues","Pichon","Queneau","Roques","Soulié","Terrier","Valois","Wacquant","Yrieix","Zyro",
            "Amiot","Bechet","Chaloux","Deneuville","Evrard","Fontan","Gravier","Huot","Jacquin","Landry",
            "Mouret","Nivelle","Papon","Querrel","Riollet","Serres","Truchot","Verdun","Watteau","Zuber"
        ]


        name="N/A"
        


        if gender == m:
            name=random.choice(male_names)
        else:
            name=random.choice(female_names)

        ## STATS

        inject_i=0

        # Shorthands: 0 (extreme underperformance), 1 (underperformance), 2 (under avg), 3 (somewhat under avg), 4 (avg), 5 (somewhat above avg), 6 (above avg), 
        # 7 (overperformance), 8 (extreme overperformance)

        grade= ["0","1","1","2","2","2","3","3","3","3","4","4","4","4","4","4","5","5","5","5","6","6","6","7","7","8"]
        a=0
        b=8
        for j in range(1,6):
            for i in range(j):
                if a!=b:
                    grade.append(a)
                    grade.append(b)
                else:
                    grade.append(a)
            a+=1
            b-=1
        

        skills=[("Skilled in Offense","Lacking in Offense"), ("Skilled in Defense","Lacking in Defense"), ("Skilled in Support","Lacking in Support"), 
        ("Skilled in Sabotage","Lacking in Sabotage"), 
        ("Skilled in Recon","Lacking in Recon"), ("Skilled in Parkour","Lacking in Parkour"), ("Skilled in Running","Lacking in Running"), ("Skilled in Swimming","Lacking in Swimming"),
        ("Skilled in Climbing","Lacking in Climbing"), ("Skilled in Digging","Lacking in Digging")]

        skill_stats={}
        for trait in skills:
            o=randint(1,3)
            if o==1 and injection_activated:
                skill_stats[trait]=mom["Stats"]["Skills"][trait]
                n=mom["Stats"]["Skills"][trait]
            elif o==2 and injection_activated:
                skill_stats[trait]=dad["Stats"]["Skills"][trait]
                n=dad["Stats"]["Skills"][trait]
            else:
                n=int(grade[randint(0,len(grade)-1)])
                skill_stats[trait]=n
            character_code["Stats"]["Skills"][trait]=n
            


        physical_traits = [
            # Strength / build
            ("Strong", "Weak"),
            ("Heavy", "Light"),
            ("Broad Frame", "Narrow Frame"),
            ("Long Reach", "Short Reach"),
            ("Strong Grip", "Weak Grip"),
            ("High Carrying Strength", "Low Carrying Strength"),

            # Speed / mobility / coordination
            ("Fast", "Slow"),
            ("Mobile", "Immobile"),
            ("Agile", "Rigid"),
            ("Graceful", "Awkward"),
            ("Dexterous", "Clumsy"),
            ("Coordinated", "Uncoordinated"),
            ("Rhythmic", "Unrhythmic"),
            ("Smooth Movements", "Abrupt Movements"),
            ("Predictable Movements", "Unpredictable Movements"),
            ("Steady", "Unsteady"),
            ("Short Reaction Time", "Long Reaction Time"),
            ("Good Reflexes", "Lacking in Reflexes"),
            ("Fast Recovery", "Slow Recovery"),
            ("Good Fine Motor Control", "Bad Fine Motor Control"),
            ("Big Range of Motion", "Small Range of Motion"),

            # Endurance / stamina / fatigue
            ("Hardy", "Delicate"),
            ("Energetic", "Lethargic"),
            ("High Stamina", "Tires Easily"),
            ("Good Running Endurance", "Bad Running Endurance"),
            ("Fatigue Resistance", "Fatigue Sensitivity"),
            ("Controlled Breathing", "Gasping"),
            ("High Lung Capacity", "Low Lung Capacity"),
            ("Relaxed", "Stiff"),

            # Pain / injury / physical resilience
            ("High Pain Tolerance", "Low Tolerance"),
            ("Not Injury-Prone", "Injury-Prone"),
            ("Strong Joints", "Frail Joints"),
            ("Healthy", "Unhealthy"),
            ("Heat-Resilient", "Heat-Sensitive"),
            ("Cold-Resilient", "Cold-Sensitive"),
            ("Nausea Resistance", "Nausea Sensitivity"),
            ("Dizziness Resistance", "Dizziness Sensitivity"),
            ("Unaffected by Motion", "Motion-Sick"),

            # Senses / awareness / perception
            ("Sensory", "Numb"),
            ("Keen Sight", "Bad Sight"),
            ("Keen Hearing", "Bad Hearing"),
            ("Keen Spatial Awareness", "Bad Spatial Awareness"),
            ("Keen Tracking Ability", "Bad Tracking Ability"),
            ("Keen Night Vision", "Bad Night Vision"),
            ("Keen 6th Sens", "Bad 6th Sens"),
            ("Keen Motion Sensitivity", "Bad Motion Sensitivity"),
            ("Good Orientation", "Bad Orientation"),

            # Posture / presentation / expression
            ("Straight Posture", "Hunched-Back Posture"),
            ("Direct Gaze", "Avoidant Gaze"),
            ("Takes a Lot of Space", "Takes Little Space"),
            ("Intimidating", "Unassuming"),
            ("Attractive", "Unattractive")

        ]

        physical_stats={}
        for trait in physical_traits:
            o=randint(1,3)
            if o==1 and injection_activated:
                physical_stats[trait]=mom["Stats"]["Physical"][trait]
                n=mom["Stats"]["Physical"][trait]
            elif o==2 and injection_activated:
                physical_stats[trait]=dad["Stats"]["Physical"][trait]
                n=dad["Stats"]["Physical"][trait]
            else:
                n=int(grade[randint(0,len(grade)-1)])
                physical_stats[trait]=n
            character_code["Stats"]["Physical"][trait]=n
            

        personality_traits = [
            ("Extraverted", "Introverted"),
            ("Warm", "Abrasive"),
            ("Assertive", "Deferential"),
            ("Lighthearted", "Earnest"),
            ("Humble", "Grandiose"),
            ("Affectionate", "Hostile"),
            ("Emotionally stable", "Emotionally volatile"),
            ("Optimistic", "Pessimistic"),
            ("Confident", "Insecure"),
            ("Cautious", "Reckless"),
            ("Guarded", "Trusting"),
            ("Empathetic", "Callous"),
            ("Driven", "Aimless"),
            ("Discreet", "Conspicuous"),
            ("Focused", "Distractible"),
            ("Selfless", "Selfish"),
            ("Tolerant", "Bigoted"),
            ("Perfectionist", "Sloppy"),
            ("Flexible", "Rigid"),
            ("Patient", "Impatient"),
            ("Organized", "Haphazard"),
            ("Deliberate", "Impulsive"),
            ("Honest", "Deceitful"),
            ("Proactive", "Fatalistic"),
            ("Serious", "Frivolous"),
            ("Polite", "Rude"),
            ("Curious", "Uninterested"),
            ("Refined", "Crude"),
            ("Benevolent", "Malevolent"),
            ("Imaginative", "Uninspired"),
            ("Lawful", "Chaotic"),
            ("Good","Evil"),
            ("Persuasive", "Unpersuasive"),
            ("Merciful", "Merciless"),

            # Social interaction
            ("Cooperative", "Combative"),
            ("Expressive", "Reserved"),
            ("Bold", "Timid"),
            ("Independent", "Dependent"),
            ("Dominant", "Submissive"),
            ("Competitive", "Noncompetitive"),
            ("Playful", "Stoic"),
            ("Formal", "Informal"),
            ("Diplomatic", "Blunt"),
            ("Approachable", "Intimidating"),
            ("Protective", "Neglectful"),
            ("Nurturing", "Detached"),

            # Emotional tendencies
            ("Forgiving", "Vindictive"),
            ("Calm", "Irritable"),
            ("Sensitive", "Insensitive"),
            ("Resilient", "Fragile"),
            ("Hopeful", "Cynical"),
            ("Secure", "Needy"),
            ("Emotionally open", "Emotionally guarded"),
            ("Even-tempered", "Temperamental"),

            # Behavioral style
            ("Reliable", "Unreliable"),
            ("Decisive", "Indecisive"),
            ("Disciplined", "Undisciplined"),
            ("Pragmatic", "Idealistic"),
            ("Methodical", "Erratic"),
            ("Resourceful", "Helpless"),
            ("Adaptable", "Inflexible"),
            ("Responsible", "Irresponsible"),
            ("Meticulous", "Careless"),
            ("Efficient", "Inefficient"),

            # Values / worldview
            ("Traditional", "Iconoclastic"),
            ("Conventional", "Eccentric"),
            ("Patriotic", "Unpatriotic"),
            ("Spiritual", "Materialistic"),
            ("Altruistic", "Greedy"),
            ("Justice-oriented", "Self-serving"),
            ("Honor-bound", "Opportunistic"),
            ("Lenient", "Punitive"),

            # Intellectual / aesthetic disposition
            ("Analytical", "Intuitive"),
            ("Creative", "Literal-minded"),
            ("Visionary", "Shortsighted"),
            ("Reflective", "Unreflective"),
            ("Cultured", "Unsophisticated"),
            ("Aesthetic", "Utilitarian"),

            # Risk / stimulation
            ("Adventurous", "Prudent"),
            ("Thrill-seeking", "Risk-averse"),
            ("Spontaneous", "Predictable"),

            # Interpersonal ethics
            ("Loyal", "Disloyal"),
            ("Sincere", "Manipulative"),
            ("Generous", "Miserly"),
            ("Protective", "Exploitative"),

            # Self-perception / ego
            ("Self-aware", "Oblivious"),
            ("Self-critical", "Self-satisfied"),
            ("Dignified", "Undignified"),
            ("Proud", "Ashamed"),

            # Energy / pace
            ("Energetic", "Lethargic"),
            ("Restless", "Complacent"),

            ("Passionate","Apathetic")
        ]

        # could be rep by, for eg : Extraverted --------------------X------ Introverted (if leaning introverted)

        personality_stats={}
        for trait in personality_traits:
            o=randint(1,4)
            if o==1 and injection_activated:
                personality_stats[trait]=mom["Stats"]["Mental"][trait]
                n=mom["Stats"]["Mental"][trait]
            elif o==2 and injection_activated:
                personality_stats[trait]=dad["Stats"]["Mental"][trait]
                n=dad["Stats"]["Mental"][trait]
            else:
                n=int(grade[randint(0,len(grade)-1)])
                personality_stats[trait]=n
            character_code["Stats"]["Mental"][trait]=n
            

        cognitive_traits = [
            # Perception
            ("Perception Accuracy", "Perceptual Distortion"),
            ("Situational Awareness", "Tunnel Vision"),

            # Processing
            ("Processing Speed", "Slow Processing"),
            ("Cognitive Load Handling", "Easily Overloaded"),

            # Executive Control
            ("Impulse Inhibition", "Impulsive Action"),
            ("Task Switching Efficiency", "Rigid Task Persistence"),
            ("Planning Horizon", "Short-Term Planning"),
            ("Cognitive Flexibility", "Cognitive Rigidity"),
            ("Executive Function Stability", "Erratic Execution"),

            # Attention Architecture
            ("Sustained Attention", "Easily Distracted"),
            ("Selective Attention", "Poor Filtering"),
            ("Attention Control", "Attention Drift"),

            # Memory Systems
            ("Working Memory Capacity", "Limited Working Memory"),
            ("Episodic Memory Accuracy", "Distorted Episodic Recall"),
            ("Semantic Memory Stability", "Unstable Knowledge Storage"),
            ("Memory Retrieval Accuracy", "Faulty Recall"),
            ("Long-Term Memory Retention", "Poor Retention"),

            # Reasoning Types
            ("Deductive Reasoning", "Logical Breakdown"),
            ("Inductive Reasoning", "Poor Generalization"),
            ("Abductive Reasoning", "Weak Best-Explanation Inference"),
            ("Pattern Recognition", "Weak Pattern Detection"),

            # Learning Mechanics
            ("Learning Efficiency", "Slow Learning"),
            ("Learning Generalization", "Rote-Limited Learning"),
            ("Error Correction Rate", "Reinforces Mistakes"),
            ("Teaching Responsiveness", "Poor Instruction Absorption"),

            # Decision Making
            ("Decision Accuracy", "Poor Judgment"),
            ("Risk Assessment Accuracy", "Poor Risk Estimation"),
            ("Outcome Prediction Accuracy", "Unreliable Forecasting"),

            # Metacognition
            ("Metacognitive Awareness", "Low Self-Monitoring"),
            ("Overconfidence Calibration", "Underconfidence/Overconfidence Bias"),
            ("Bias Resistance", "Highly Biased Thinking"),

            # Domain Intelligence
            ("Combat Reasoning", "Poor Combat Intelligence"),
            ("Social Reasoning", "Poor Social Judgment"),
            ("Technical Reasoning", "Poor Technical Problem Solving")
        ]

        cognitive_stats={}
        for trait in cognitive_traits:
            o=randint(1,3)
            if o==1 and injection_activated:
                cognitive_stats[trait]=mom["Stats"]["Cognitive"][trait]
                n=mom["Stats"]["Cognitive"][trait]
            elif o==2 and injection_activated:
                cognitive_stats[trait]=dad["Stats"]["Cognitive"][trait]
                n=dad["Stats"]["Cognitive"][trait]
            else:
                n=int(grade[randint(0,len(grade)-1)])
                cognitive_stats[trait]=n
            character_code["Stats"]["Cognitive"][trait]=n
            

        # issues

        issues_traits = [
            # Neurodevelopmental disorders
            "Attention-Deficit/Hyperactivity Disorder (ADHD)",
            "Autism Spectrum Disorder",
            "Intellectual Developmental Disorder",
            "Communication Disorders",
            "Specific Learning Disorders",

            # Trauma and stress-related disorders
            "Post-Traumatic Stress Disorder (PTSD)",
            "Complex PTSD",
            "Acute Stress Disorder",
            "Adjustment Disorders",
            "Reactive Attachment Disorder",
            "Disinhibited Social Engagement Disorder",

            # Dissociative disorders
            "Dissociative Identity Disorder",
            "Depersonalization/Derealization Disorder",
            "Dissociative Amnesia",

            # Eating and feeding disorders
            "Anorexia Nervosa",
            "Bulimia Nervosa",
            "Binge-Eating Disorder",
            "Avoidant/Restrictive Food Intake Disorder (ARFID)",

            # Sleep-wake disorders
            "Insomnia Disorder",
            "Narcolepsy",
            "Hypersomnolence Disorder",
            "Circadian Rhythm Sleep Disorders",
            "Parasomnias",

            # Substance-related and addictive disorders
            "Alcohol Use Disorder",
            "Opioid Use Disorder",
            "Stimulant Use Disorder",
            "Cannabis Use Disorder",
            "Sedative, Hypnotic, or Anxiolytic Use Disorder",
            "Gambling Disorder",

            # Neurocognitive disorders
            "Delirium",
            "Major Neurocognitive Disorder",
            "Mild Neurocognitive Disorder",

            # Somatic symptom and related disorders
            "Somatic Symptom Disorder",
            "Illness Anxiety Disorder",
            "Conversion Disorder",

            # Psychotic spectrum disorders
            "Schizophrenia",
            "Schizoaffective Disorder",
            "Brief Psychotic Disorder",
            "Delusional Disorder",
            "Substance-Induced Psychotic Disorder",

            # Mood disorders
            "Major Depressive Disorder",
            "Bipolar Disorder",
            "Cyclothymic Disorder",

            # Anxiety disorders
            "Generalized Anxiety Disorder",
            "Panic Disorder",
            "Social Anxiety Disorder",
            "Specific Phobias",

            # Obsessive-compulsive and related disorders
            "Obsessive-Compulsive Disorder",
            "Body Dysmorphic Disorder",
            "Hoarding Disorder",
            "Trichotillomania",
            "Excoriation Disorder",

            # Personality disorders
            "Narcissistic Personality Disorder",
            "Antisocial Personality Disorder",
            "Borderline Personality Disorder",
            "Histrionic Personality Disorder",
            "Avoidant Personality Disorder",
            "Dependent Personality Disorder",
            "Obsessive-Compulsive Personality Disorder",
            "Schizoid Personality Disorder",
            "Schizotypal Personality Disorder",

            # Impulse-control / disruptive / conduct disorders
            "Intermittent Explosive Disorder",
            "Kleptomania",
            "Pyromania",
            "Oppositional Defiant Disorder",
            "Conduct Disorder",

            # Paraphilic disorders (umbrella category)
            "Paraphilic Disorders"
        ]

        issues_stats={}
        for trait in issues_traits:
            o=randint(1,4)
            if o==1 and injection_activated:
                issues_stats[trait]=mom["Stats"]["Issues"][trait]
                n=mom["Stats"]["Issues"][trait]
            elif o==2 and injection_activated:
                issues_stats[trait]=dad["Stats"]["Issues"][trait]
                n=dad["Stats"]["Issues"][trait]
            else:
                n=randint(1,100)
                issues_stats[trait]=n
            character_code["Stats"]["Issues"][trait]=n
            

        # beliefs


        ## IDENTITY
        if gender==m:
            printed_gender= "Male"
        else:
            printed_gender= "Female"
        

        o=randint(1,10)

        if (o==1 and age>17) or not injection_activated:
            num = randint(1, 918)
            if num<=10:
                status= "Foreign Visitor"
            elif num<=30:
                status= "Unidentified"
            elif num<=110:
                status= "Slave"
            elif num<=696:
                status= "Free Laborer"
            elif num<=821:
                status= "Merchant"
            elif num<=891:
                status= "Lower Clergy"
            elif num<=900:
                status= "Military"
            elif num<=915:
                status= "Aristocrat"
            else:
                status= "Upper Clergy"
        else:
            status=dad["Basic Info"]["Status"]
        if settings["status"]!="":
            status=settings["status"]
        character_code["Basic Info"]["Status"]=status
        

        
        o=randint(1,5)
        if (o==1 and age>16) or not injection_activated:
            start=1
            networths={
                "extreme poverty":[80,60,20,1,40],
                "poverty":[95,85,50,10,70],
                "unreliable comfort":[100,99,80,25,80],
                "comfort":[0,100,90,50,90],
                "wealth":[0,0,99,80,99],
                "great wealth":[0,0,100,100,100]
            }
            if status=="Slave":
                z=0
            elif status=="Free Laborer":
                z=1
            elif status=="Merchant":
                z=2
            elif status=="Aristocrat" or status=="Upper Clergy":
                z=3
            elif status=="Unidentified" or status=="Foreign Visitor" or status=="Lower Clergy" or status=="Military":
                z=4
            x = randint(1, 100)
            for i in networths:
                if x <= networths[i][z]:
                    networth = i
                    
                    break
        else:
            networth=dad["Basic Info"]["Networth"]
        character_code["Basic Info"]["Networth"]=networth
        

        
        origins=[("Fictional Country A",0,400),("Fictional Country B",401,805),("Fictional Country C",804,900),("Fictional Country D",901,950),
                 ("Unidentified Country",951,1000)]
        x=randint(0,1000)

        if not injection_activated:
            for i in range(len(origins)):
                if x>=origins[i][1] and x<=origins[i][2]:
                    origin=origins[i][0]
        else:
            o=randint(0,1)
            if o==0:
                origin=dad["Basic Info"]["Origin"]
            else:
                origin=mom["Basic Info"]["Origin"]
        if settings["origin"]!="":
            origin=settings["origin"]
        character_code["Basic Info"]["Origin"]=origin
        


        
        num=randint(0,100)
        if age<10:
            if num<1:
                spouse_num=1
            else:
                spouse_num=0
        elif age <17:
            if num<10:
                spouse_num=1
            else:
                spouse_num=0
        elif age<30:
            if num<75:
                spouse_num=1
            elif num<76:
                spouse_num=2
            else:
                spouse_num=0
        elif age<60:
            if num<95:
                spouse_num=1
            elif num<96:
                spouse_num=2
            else:
                spouse_num=0
        else:
            if num<35:
                spouse_num=1
            elif num<36:
                spouse_num=2
            else:
                spouse_num=0


        if not injection_activated:
            surname=surnames[randint(0,len(surnames)-1)]
        else:
            if Geno=="She" and spouse_num>0:
                surname=surnames[randint(0,len(surnames)-1)]
            else:
                surname= dad["Basic Info"]["Surname"]
        character_code["Basic Info"]["Surname"]=surname
        

        # for castaways, criminals
        criminal_jobs = [
        "Pickpocket",
        "Purse Cutter",
        "Purse Snatcher",
        "Stall Pilferer",
        "Marketstall Burglar",
        "Housebreaker",
        "Night Burglar",
        "Cellar Burglar",
        "temple Burglar",
        "Temple Robber",
        "Grave Robber",
        "Tomb Robber",
        "Body Snatcher",
        "Gallows Body Thief",
        "Highwayman",
        "Footpad",
        "Stagecoach Robber",
        "Coach Ambusher",
        "Road Robber",
        "Turnpike Robber",
        "Tollgate Robber",
        "Bridge Toll Extortionist",
        "Ferry Pirate",
        "Cart Robber",
        "Wagon Hijacker",
        "Pack Animal Thief",
        "Horse Thief",
        "Mule Thief",
        "Ox Thief",
        "Camel Thief",
        "Sheep Stealer",
        "Cattle Rustler",
        "Swine Stealer",
        "Goat Thief",
        "Duck Stealer",
        "Bird Poacher",
        "Deer Poacher",
        "River Poacher",
        "Forest Poacher",
        "Licensed Poacher",
        "Falcon Thief",
        "Hawk Stealer",
        "Beehive Thief",
        "Orchard Raider",
        "Vineyard Pillager",
        "Barn Raider",
        "Hay Thief",
        "Grain Thief",
        "Seed Grain Thief",
        "Smokehouse Thief",
        "Cellar Raider",
        "Pantry Pilferer",
        "Kitchen Pilferer",
        "Linen Thief",
        "Cloak Thief",
        "Jewelry Thief",
        "Ring Snatcher",
        "Belt Knife Thief",
        "Cloth Thief",
        "Timber Thief",
        "Coal Thief",
        "Metal Ore Thief",
        "Ship Timber Thief",
        "Armory Thief",
        "Sword Thief",
        "Armor Thief",
        "Arrow Thief",
        "Stable Hand Pilferer",
        "House Servant Pilferer",
        "Servant Accomplice",
        "Fence For Stolen Goods",
        "Receiver Of Stolen Goods",
        "Embezzling Steward",
        "Trustee Embezzler",
        "Cargo Pilferer",
        "Warehouse Pilferer",
        "Dockside Thief",
        "Port Looter",
        "Siege Looter",
        "Battlefield Plunderer",
        "Ransacker Of The Dead",
        "Corpse Robber",
        "Pirate",
        "Corsair",
        "Privateer Turned Rogue",
        "River Pirate",
        "Marsh Bandit",
        "Forest Bandit",
        "Mountain Bandit",
        "Desert Bandit",
        "Brigand",
        "Bandit Captain",
        "Kidnapper",
        "Child Abductor",
        "Hostage Taker",
        "Ransom Collector",
        "Slave Raider",
        "Slave Smuggler",
        "Slave Trader",
        "Runaway Slave Catcher",
        "Murderer For Hire",
        "Assassin",
        "Poisoner",
        "Wife Poisoner",
        "Serial Poisoner",
        "Infanticide",
        "Child Murderer",
        "Manslayer In A Brawl",
        "Felonious Slayer",
        "Arsonist",
        "Barn Burner",
        "Haystack Arsonist",
        "Field Burner",
        "Village Incendiarist",
        "Well Poisoner",
        "Extortionist",
        "Blackmailer",
        "Bribe Taker",
        "Bribe Giver",
        "Corrupt Tax Collector",
        "Corrupt Magistrate",
        "Corrupt Bailiff",
        "Bribed Watchman",
        "Guard Bribee",
        "Counterfeit Coin Maker",
        "Coin Clipper",
        "Coin Debaser",
        "False Money Passer",
        "Forger Of Seals",
        "Forger Of Charters",
        "Forger Of Writs",
        "Forger Of Deeds",
        "Forger Of Testaments",
        "Forged Testament Beneficiary",
        "Forger Of Passports",
        "Merchant Fraudster",
        "Market Cheat",
        "Weights And Measures Cheat",
        "Coin-Scale Fraudster",
        "False Bankrupt",
        "Confidence Trickster",
        "Fortune Fraudster",
        "Miracle Fraudster",
        "Quack Doctor",
        "Apothecary Fraud",
        "Fake Alchemist",
        "False Relic Seller",
        "Holy Relic Fraud",
        "Indulgence Seller Fraud",
        "Clergy Impostor",
        "Pilgrim Impostor",
        "Monk Impostor",
        "Nun Impostor",
        "Fake Saint Cult Leader",
        "Potion Seller Of Poisons",
        "Herbal Poison Merchant",
        "Midwife Poisoner",
        "Wrecker Of Ships",
        "Ship Scuttler",
        "Cargo Jettison Fraudster",
        "Smuggler",
        "Contraband Trader",
        "Salt Smuggler",
        "Wine Smuggler",
        "Silk Smuggler",
        "Customs Evader",
        "Grain Hoarder",
        "Corn Regrater",
        "Grain Regrater",
        "Usurer",
        "Loan Shark",
        "Debt Dodger",
        "Land Usurper",
        "Boundary Stone Mover",
        "Boundary Fraudster",
        "Water Rights Violator",
        "Mill Rights Violator",
        "Common Land Encroacher",
        "Forest Encroacher",
        "Grazing Rights Violator",
        "Fisheries Poacher",
        "Shepherd Trespasser",
        "Guild Oath Violator",
        "Guild Counterfeiter",
        "Street Robber",
        "Roadside Extortionist",
        "Armed Escort Bandit",
        "Seditionary Pamphleteer",
        "Riot Instigator",
        "Mob Ringleader",
        "Lynch Mob Leader",
        "False Witness",
        "Perjurer",
        "Oath Breaker",
        "Jury Fixer",
        "Jury Bribee",
        "Prison Breaker",
        "Gaol Escapee",
        "Jailbreaker",
        "Deserter From Levy",

        "Fence For Smuggled Salt",
        "Tithe Withholder",
        "Tax Evasion Broker",
        "Manorial Rent Dodger",
        "Boundary Raiser",
        "Counterfeit Seal Engraver",
        "Wax Seal Forger",
        "Letter Forger",
        "Missing-Page Scribe",
        "False Heraldic Claimant",
        "Arms Impostor",
        "Pretender To A Title",
        "False Heir",
        "Estate Fraudster",
        "Dowry Swindler",
        "Marriage Fraudster",
        "Betrothal Swindler",
        "Convent Embezzler",
        "Priory Pilferer",
        "Abbey Looter",
        "Monastery Burglar",
        "Sacristy Robber",
        "Altar Vessel Thief",
        "Candle Wax Thief",
        "Bell Metal Thief",
        "temple Plate Thief",
        "Relic Box Burglar",
        "Pilgrim Robber",
        "Roadside Pilgrim Mugger",
        "Innroom Burglar",
        "Tavern Pickpocket",
        "Dice Cheat",
        "Card Cheat",
        "Loaded Dice Swindler",
        "Three-Card Cheat",
        "Shell Game Operator",
        "Horse Race Fixer",
        "Cockfight Fixer",
        "Wrestling Fixer",
        "Fake Moneylender",
        "Pawnshop Fraudster",
        "Loan Contract Forger",
        "Debt Note Forger",
        "Market Inspector Bribee",
        "Customs Clerk Bribee",
        "Dock Weight Faker",
        "False Assayer",
        "Metal Alloy Swindler",
        "Tin-Soldier Merchant",
        "Fake Pewter Dealer",
        "Salt Adulterator",
        "Spice Adulterator",
        "Wine Waterer",
        "Ale Waterer",
        "Bread Adulterator",
        "Flour Adulterator",
        "Meat Salter",
        "Fish Repacker",
        "Dimed Coin Clipper",
        "Pocket Pistol Fraudster",
        "Lantern Thief",
        "Torch Thief",
        "Firewood Pilferer",
        "Hearth Wood Thief",
        "Fence Crop Grazer",
        "Night Reaper",
        "River Net Stealer",
        "Fishing Net Cutter",
        "Fish Trap Robber",
        "Irrigation Channel Saboteur",
        "Millstream Saboteur",
        "Dam Breacher",
        "Bridge Burners' Accomplice",
        "Road Culvert Saboteur",
        "Fence Cutter",
        "Hedge Cutter For Gain",
        "Gate Lifter",
        "Stable Breaker",
        "Barn Lock Picker",
        "Storehouse Breaker",
        "Granary Burglar",
        "Smokehouse Burglar",
        "Wine Cellar Robber",
        "Apiary Robber",
        "Grape Press Thief",
        "Olive Press Thief",
        "Vintner's Assistant Pilferer",
        "Miller's Assistant Pilferer",
        "Baker's Assistant Pilferer",
        "Butcher's Assistant Pilferer",
        "Smith's Assistant Pilferer",
        "Carpenter's Assistant Pilferer",
        "Loom Room Pilferer",
        "Fuller's Assistant Pilferer",
        "Dyer's Assistant Pilferer",
        "Tanner's Assistant Pilferer",
        "Leather Scraps Thief",
        "Hide Thief",
        "Fur Thief",
        "Wool Thief",
        "Thread Thief",
        "Needle Thief",
        "Spindle Thief",
        "Loom Thief",
        "Weaver's Bolt Thief",
        "Sail Cloth Thief",
        "Rope Thief",
        "Anchor Thief",
        "Chain Thief",
        "Nail Thief",
        "Horseshoe Thief",
        "Harness Thief",
        "Saddle Thief",
        "Bit And Bridle Thief",
        "Cartwheel Thief",
        "Axle Thief",
        "Wheelwright Fraudster",
        "False Auctioneer",
        "Auction Rigging Broker",
        "Market Stall Squatter",
        "Street Vendor Impostor",
        "Peddler Of Knockoffs",
        "Knockoff Cloth Seller",
        "False Gold Merchant",
        "Fake Gem Seller",
        "Glass Gem Swindler",
        "Pearl Adulterator",
        "Ivory Forger",
        "Bone Carver Fraudster",
        "Relic Bone Forger",
        "Oracle Impostor",
        "Seer Impostor",
        "Astrologer Fraudster",
        "Witchcraft Accuser For Hire",
        "Slanderous Informer",
        "False Accuser",
        "Inquisitor's Informant",
        "Prison Informer",
        "Escape Guide",
        "Smugglers' Guide",
        "Bandits' Guide",
        "Outlaw Quartermaster",
        "Raider Scout",
        "Vanguard Marauder",
        "Rear Guard Deserter",
        "Mercenary Mutineer",
        "Soldier Mutineer",
        "Militia Rebel",
        "Rebel Standard Bearer",
        "Castle Traitor",
        "Gate Opener For Enemies",
        "Sentry Sleeper",
        "Watchman Sleeper",
        "Alarm Bell Silencer",
        "Town Crier Impostor",
        "False Messenger",
        "Royal Courier Robber",
        "Letter Tamperer",
        "Parcel Tamperer",
        "Sealed Package Openers",
        "Provision Skimmer",
        "Supply Wagon Skimmer",
        "Granary Rat",
        "Field Gleaner By Stealth",
        "Orchard Gleaner By Stealth",
        "Common Right Abuser",
        "Tenant Crop Raiser",
        "Rent Withholder",
        "Feudal Service Dodger",
        "Corvée Dodger",
        "Militia Dodger",
        "Draft Dodger",
        "Weapon Bearer For Rebels",
        "Arms Smuggler",
        "Crossbow Smuggler",
        "Powder Smuggler",
        "Matchlock Smuggler",
        "Gunpowder Smuggler",
        "Fortification Saboteur",
        "Rampart Saboteur",
        "Gatehouse Arsonist",
        "Drawbridge Saboteur",
        "Moat Polluter",
        "Water Wheel Saboteur",
        "Forge Saboteur",
        "Workshop Arsonist",
        "Loom Saboteur",
        "Shipyard Saboteur",
        "Dock Crane Saboteur",
        "Granary Firestarter",
        "Forest Firestarter",
        "Pasture Firestarter",
        "Cattle Stampeder",
        "Horse Stampeder",
        "Villager Beater",
        "Tavern Brawler",
        "Street Knifeman",
        "Duelling Cheat",
        "False Witness Against A Neighbor",
        "Bride Price Swindler",
        "Dowry Clawer",
        "Funeral Mourner Impostor",
        "Inheritance Snatcher",
        "Widow Swindler",
        "Orphan Property Grabber",
        "Guardian Embezzler",
        "Ward Abuser",
        "Slave Trader",
        "Bonded Labor Dealer",
        "Runaway Slave Harbormaster",
        "Manhunter",
        "Press Gang Leader",
        "Forced Recruiter",
        "Kidnap For Labor",
        "Mine Runner Thief",
        "Quarry Stone Thief",
        "Lumber Camp Thief",
        "Forge Coal Pilferer",
        "Salt Pan Sneak",
        "Fish Market Cheat",
        "Cloth Bolt Cutter",
        "Tailor Shop Pilferer",
        "Seamstress Shop Pilferer",
        "Barber-Surgeon Fraudster",
        "Herbalist Swindler",
        "Wise Woman Fraudster",
        "Charm Seller",
        "Amulet Forger",
        "Blessing Counterfeiter",
        "Prayer Seller",
        "Exorcist Impostor",
        "Pilgrimage Guide Fraudster",
        "Road Toll Evasion Ring Leader",
        "Feud Instigator",
        "Blood Feud Avenger",
        "Mercy Killer",
        "Mercenary Slayer",
        "Bounty Fraudster",
        "False Bounty Hunter",
        "Crown Jewels Mule",
        "Treasury Informant",
        "Castle Insider Thief",
        "Palace Servant Pilferer",
        "Judge Bribee",
        "Clerk Bribee",
        "Scribe Bribee",
        "Notary Bribee",
        "Interpreter Bribee",
        "Witness Bribee",
        "Hostler Pilferer",
        "Groom Thief",
        "Stable Boy Accomplice",
        "Caravansary Robber",
        "Desert Caravan Raider",
        "Mountain Pass Robber",
        "Forest Road Ambusher",
        "Cave Hideout Brigand",
        "Border Crossing Smuggler",
        "Frontier Bandit",
        "Village Night Raider",
        "Town Gate Sneak",
        "Wall Climber",
        "Ladder Man For Burglars",
        "Lock Picker",
        "Door-Bar Raiser",
        "Window Climber",
        "Roof Tiler Thief",
        "Chimney Squeaker",
        "Cellar Hole Digger",
        "Tunnel Burglar",
        "Mine Tunnel Burglar",
        "Treasure Map Forger",
        "False Claimant To Sunken Cargo",
        "Shipwreck Plunderer",
        "Beacon Spoiler",
        "Lighthouse Looters' Accomplice",
        "Harbor Signal Saboteur",
        "Net Mender Thief",
        "Saltworks Thief",
        "Herd Stealer",
        "Flock Stealer",
        "Crop Raker",
        "Sheaf Stealer",
        "Straw Thief",
        "Manure Thief",
        "Irrigation Water Thief",
        "Tree Logger Without Right",
        "Charcoal Burner Without License",
        "Peat Thief",
        "Peasant Grain Hoarder",
        "Court Slanderer",
        "Village Gossip Infiltrator",
        "Spy For A Rival Lord",
        "Messenger Interceptor",
        "Envoy Robber",
        "Road Tax Collector's Crook",
        "Bridge Keeper Crook",
        "Harbor Master Crook"
    ]
        # for industry laborers
        industry_jobs = [
            # Textile industry
            "Spinner",
            "Weaver",
            "Fuller",
            "Dyer",
            "Tenter / cloth stretcher",
            "Rag sorter",
            "Carder",
            "Fustian cutter",
            "Linen bleacher",
            "Hosiery worker",
            "Stocking maker",
            "Apprentice thread maker",
            "Twist maker",

            # Metalworking / foundries
            "Iron worker",
            "Forge helper",
            "Foundry worker",
            "Bell founder",
            "Assisting blacksmith",
            "Assisting silversmith",
            "Coppersmith’s assistant",
            "Tinsmith’s assistant",
            "Brass caster’s assistant",
            "Lead worker",
            "Copper miner’s assistant",
            "Tin miner’s helper",

            # Pottery / ceramics
            "Apprentice potter",
            "Potter kiln stoker",
            "Potter’s assistant",
            "Tile maker’s assistant",
            "Porcelain painter’s assistant",
            "Clay preparer",
            "Glaze maker",

            # Glasswork
            "Glass blower’s assistant",
            "Glass cutter’s assistant",
            "Glass stainer",
            "Lead glass polisher",

            # Paper / printing
            "Paper mill worker",
            "Rag beater",
            "Apprentice printer",
            "Bookbinder’s assistant",
            "Ink maker’s assistant",

            # Chemicals / other early industrial work
            "Soap boiler’s assistant",
            "Tallow worker",
            "Candle dipper",
            "Potash maker",
            "Lime burner",

            # Construction-related proto-industrial labor
            "Brick kiln stoker",
            "Brick maker",
            "Charcoal stacker",
            "Mortar mixer",
            "Stone polisher",
            "Stone carver’s assistant",
            "Roof tiler’s assistant",
            "Plasterer’s assistant",
            "Window glass stainer",

            # Miscellaneous
            "Apprentice machinist",
            "Tool maker’s assistant",
            "Rope maker",
            "Rope twister",
            "Cord maker",
            "Wheelwright’s assistant",
            "Coach builder’s assistant",
            "Shipwright’s assistant",
            "Canal or river barge loader",
            "Foundry laborer",
            "Millwright’s assistant"
        ] # 66
        # for non-touristic foreigners, unidentifieds
        odd_jobs = [
        'Rat Catcher',
        'Dog Whipper',
        'Knocker Upper',
        'Link Boy',
        'Mudlark',
        'Night Soil Collector',
        'Gong Farmer',
        'Pure Finder',
        'Rag And Bone Collector',
        'Bone Picker',
        'Cinder Gatherer',
        'Ash Sifter',
        'Street Sweeper',
        'Crossing Sweeper',
        'Dung Carter',
        'Offal Collector',
        'Dead Animal Remover',
        'Dog Skinner',
        'Horse Knacker Assistant',
        'Leech Collector',
        'Worm Gatherer',
        'Eel Catcher',
        'Frog Catcher',
        'Snail Collector',
        'Feather Gatherer',
        'Moss Gatherer',
        'Firewood Scavenger',
        'Driftwood Collector',
        'Water Carrier',
        'Sand Seller',
        'Gravel Gatherer',
        'Clay Digging Laborer',
        'Peat Cutter',
        'Charcoal Burner',
        'Pitch Collector',
        'Resin Gatherer',
        'Salt Pan Worker',
        'Salt Carrier',
        'Tallow Scraper',
        'Grease Collector',
        'Fat Melter',
        'Soap Scrap Collector',
        'Candle Stub Collector',
        'Broken Glass Collector',
        'Scrap Metal Gatherer',
        'Old Iron Collector',
        'Bottle Picker',
        'Paper Scrap Collector',
        'Rope Unpicker',
        'Oakum Picker',
        'Sail Rag Picker',
        'Cloth Rag Sorter',
        'Secondhand Clothes Hawker',
        'Street Hawker',
        'Ballad Seller',
        'Pamphlet Hawker',
        'Cheap Print Seller',
        'Penny Toy Seller',
        'Fruit Hawker',
        'Fish Hawker',
        'Pie Seller',
        'Milk Carrier',
        'Water Seller',
        'Ale Runner',
        'Food Errand Runner',
        'Message Runner',
        'Porter For Hire',
        'Day Laborer For Hire',
        'Cart Pusher',
        'Wheelbarrow Carrier',
        'Load Carrier',
        'Pack Carrier',
        'Baggage Carrier',
        'Dock Porter',
        'Ship Unloader',
        'Coal Heaver',
        'Timber Carrier',
        'Brick Carrier',
        'Stone Carrier',
        'Lime Carrier',
        'Market Porter',
        'Grain Sack Carrier',
        'Mill Runner',
        'Field Gleaner',
        'Crop Gleaner',
        'Apple Gatherer',
        'Nut Gatherer',
        'Hedge Trimmer',
        'Ditch Cleaner',
        'Drain Unclogger',
        'Well Cleaner',
        'Privy Cleaner',
        'Chimney Sweep Boy',
        'Soot Collector',
        'Ash Pit Cleaner',
        'Stable Cleaner',
        'Street Dung Collector',
        'Pig Driver',
        'Goose Driver',
        'Chicken Drover',
        'Stray Animal Catcher',
        'Dog Catcher',
        'Vermin Killer',
        'Crow Scarecrow',
        'Field Bird Scarer',
        'Night Watch Assistant',
        'Rattle Watchman',
        'Fire Watcher',
        'Bell Ringer For Hire',
        'Alarm Raiser',
        'Town Messenger',
        'Errand Boy',
        'Apprentice For Hire',
        'Servant For A Day',
        'Temporary Stable Hand',
        'Temporary Kitchen Help',
        'Kitchen Scullion',
        'Laundry Carrier',
        'Clothes Washer For Hire',
        'Clothes Mender',
        'Shoe Patcher',
        'Boot Cleaner',
        'Knife Cleaner',
        'Pot Cleaner',
        'Pan Scourer',
        'Window Cleaner',
        'Floor Scrubber',
        'Bed Straw Replacer',
        'Mattress Beater',
        'Dust Beater',
        'Carpet Beater',
        'Tent Mender',
        'Sail Patcher',
        'Net Repairer',
        'Basket Mender',
        'Chair Bottomer',
        'Fence Mender',
        'Gate Repairer',
        'Cart Repair Helper',
        'Wheel Greaser',
        'Axle Greaser',
        'Lamp Lighter',
        'Candle Lighter',
        'Torch Bearer',
        'Funeral Mute',
        'Pallbearer For Hire',
        'Grave Digger Assistant',
        'Corpse Carrier',
        'Shroud Washer',
        'Body Washer',
        'Execution Assistant',
        'Public Punishment Assistant',
        'Stocks Keeper Assistant',
        'Chain Carrier',
        'Road Repair Laborer',
        'Pothole Filler',
        'Bridge Cleaner',
        'Canal Dredger',
        'River Debris Collector',
        'Boat Towing Walker',
        'Towpath Laborer',
        'Ferry Helper',
        'Boat Loader',
        'Net Hauler',
        'Fish Gutter',
        'Fish Cleaner',
        'Shellfish Gatherer',
        'Oyster Opener',
        'Market Stall Minder',
        'Queue Holder',
        'Place Keeper',
        'Crowd Pusher',
        'Street Performer Assistant',
        'Juggler Assistant',
        'Animal Baiting Assistant',
        'Bear Baiting Attendant',
        'Dog Fight Attendant',
        'Game Carrier',
        'Hunting Helper',
        'Trap Checker',
        'Snare Setter',
        'Game Cleaner',
        'Skin Scraper',
        'Hide Cleaner',
        'Leather Scrap Collector',
        'Tallow Candle Scrap Seller',
        'Ash Fertilizer Seller',
        'Dung Fertilizer Seller',
        'Urine Collector',
        'Urine Seller',
        'Fulling Assistant',
        'Cloth Beater',
        'Wool Picker',
        'Flax Breaker',
        'Hemp Cleaner',
        'Thread Spinner For Hire',
        'Yarn Winder',
        'Spindle Turner',
        'Market Shouter',
        'Price Caller',
        'Debt Runner',
        'Rent Collector Assistant',
        'Toll Gate Helper',
        'Gate Opener',
        'Door Keeper For Hire'
    ]
        # for slaves (in the name)
        workslave_jobs = [
        "Field Hand",
        "Cane Cutter",
        "Sugar Boiling Worker",
        "Mill Feeder",
        "Cotton Picker",
        "Tobacco Harvester",
        "Rice Planter",
        "Indigo Harvester",
        "Coffee Picker",
        "Cocoa Gatherer",
        "Horticultural Laborer",
        "Ditch Digger",
        "Irrigation Digger",
        "Drainage Worker",
        "Swamp Reclaimer",
        "Brick Maker",
        "Brick Layer",
        "Stone Quarry Worker",
        "Limestone Cutter",
        "Timber Cutter",
        "Log Raft Crew",
        "Sawmill Worker",
        "Shipyard Laborer",
        "Dock Loader",
        "Wharf Porter",
        "Cargo Unloader",
        "Rope Maker",
        "Sail Maker",
        "Tar Burner",
        "Pitch Maker",
        "Iron Ore Miner",
        "Coal Miner",
        "Gold Miner",
        "Silver Miner",
        "Salt Pan Worker",
        "Salt Harvester",
        "Sugar Mill Worker",
        "Cane Mill Operator",
        "Furnace Tender",
        "Metal Smelter",
        "Blacksmith Helper",
        "Carpenter Helper",
        "Cooper",
        "Barrel Maker",
        "Tannery Laborer",
        "Leather Currier",
        "Herdsman",
        "Cattle Driver",
        "Horse Groom",
        "Stable Hand",
        "Ranch Hand",
        "Shepherd",
        "Fisherman",
        "Pearl Diver",
        "Shellfish Gatherer",
        "Oyster Gatherer",
        "Net Mender",
        "Boat Oarsman",
        "Canoe Builder",
        "Canal Digger",
        "Road Builder",
        "Bridge Builder",
        "Fortification Laborer",
        "Wall Builder",
        "Earthworks Laborer",
        "Trench Digger",
        "Quarry Hauler",
        "Cart Driver",
        "Pack Mule Handler",
        "Market Porter",
        "Grain Thresher",
        "Grain Sifter",
        "Mill Stone Feeder",
        "Brewer's Assistant",
        "Distillery Worker",
        "Candle Maker",
        "Soap Boiler",
        "Pottery Maker",
        "Kiln Tender",
        "Weaving Loom Worker",
        "Spinner",
        "Flax Retter",
        "Hemp Breaker",
        "Fiber Scutcher",
        "Dye Worker",
        "Indigo Vat Tender",
        "Plantation Carpenter",
        "Plantation Cooper",
        "Surveyor's Chain Carrier",
        "Trail Blazer",
        "Messenger",
        "Guard Patrolman",
        "Watchman",
        "Boundary Marker",
        "Land Clearing Worker",
        "Brush Burner",
        "Seed Planter",
        "Weeder",
        "Crop Sorter",
        "Harvest Loader",
    ]
        houseslave_jobs=[
        "Cook",
        "Kitchen Worker",
        "Server",
        "Butler",
        "Footman",
        "Valet",
        "Lady's Maid",
        "Housemaid",
        "Cleaner",
        "Launderer",
        "Ironer",
        "Seamstress",
        "Child Caregiver",
        "Nurse",
        "Chamber Attendant",
        "Bed Maker",
        "Fire Tender",
        "Water Carrier",
        "Pantry Worker",
        "Cellar Keeper",
        "Storekeeper",
        "Errand Runner",
        "Coach Attendant",
        "Doorkeeper",
        "General House Servant",
    ]
        contractedslave_jobs=[
            "Specialized in Acting",
            "Specialized in Recon",
            "Specialized in Combat",
            "Specialized in Art",
            "Specialized in Manual Labor",
            "Specialized in Service",
            "Specialized in Cleaning"
        ]
        workhouse_jobs_m=[
            "Stone Breaker",
            "Farmhand",
            "Scullery and Porter Worker"
        ]
        workhouse_jobs_f=[
            "Spinner",
            "Oakum Picker",
            "Laundry Worker",
            "Scullery and Porter Worker"
        ]
        showslave_jobs=[
        "Dancer",
        "Stage Dancer",
        "Festival Dancer",
        "Singer",
        "Choir Singer",
        "Musician",
        "Instrumentalist",
        "Drummer",
        "Tambourine Player",
        "Fife Player",
        "Minstrel",
        "Street Performer",
        "Actor",
        "Theatre Performer",
        "Storyteller",
        "Puppeteer",
        "Acrobat",
        "Juggler",
        "Clown",
        "Mime",
        "Tightrope Walker",
        "Rope Dancer",
        "Fire Performer",
        "Parade Performer",
        "Ceremonial Entertainer",
        "Prostitute"
        ]
        # for muck workers
        muck_jobs=[
        "Sewer Cleaner",
        "Night Soil Collector",
        "Cesspit Emptier",
        "Privy Cleaner",
        "Public Latrine Cleaner",
        "Street Sweeper",
        "Dead Animal Remover",
        "Butchery Offal Handler",
        "Slaughterhouse Worker",
        "Tallow Render Worker",
        "Grease Collector",
        "Fish Gutting Worker",
        "Fish Scale Scraper",
        "Fish Market Cleaner",
        "Abattoir Blood Drainer",
        "Bone Boiler",
        "Hide Flesher",
        "Tannery Lime Pit Worker",
        "Tannery Hair Removal Worker",
        "Leather Fleshing Worker",
        "Wool Scourer",
        "Fulling Mill Worker",
        "Dung Spreader",
        "Manure Collector",
        "Stable Waste Cleaner",
        "Horse Stable Mucker",
        "Pig Sty Cleaner",
        "Cow Shed Cleaner",
        "Animal Carcass Burner",
        "Grave Digger",
        "Ossuary Cleaner",
        "Hospital Orderly",
        "Plague Pit Worker",
        "Leper Colony Attendant",
        "Bathhouse Cleaner",
        "Public Bath Scrubber",
        "Laundry Ash Handler",
        "Linen Bleacher",
        "Chimney Sweep",
        "Furnace Ash Shoveler",
        "Foundry Slag Remover",
        "Forge Scale Cleaner",
        "Metal Scrap Sorter",
        "Coal Sifter",
        "Mine Shaft Cleaner",
        "Mine Drainage Worker",
        "Ore Washer",
        "Smelting Furnace Cleaner",
        "Tar Barrel Cleaner",
        "Pitch Vat Worker",
        "Oil Press Waste Handler",
        "Soap Boiling Residue Cleaner",
        "Candle Tallow Handler",
        "Refuse Cart Driver",
        "Dump Site Worker",
        "Garbage Picker",
        "Street Refuse Sorter",
        "Rat Catcher",
        "Pest Exterminator",
        "Maggot Infested Grain Sorter",
        "Spoiled Grain Remover",
        "Moldy Storage Cleaner",
        "Cellar Mold Scraper",
        "Ship Bilge Cleaner",
        "Harbor Waste Collector",
        "Dock Rot Cleaner",
        "Fish Gut Waste Dumper",
        "Slaughter Waste Hauler",
        "Human Waste Transporter",
        "Dung Cart Pusher",
        "Open Sewer Channel Worker",
        "Drain Dredger",
        "Flood Mud Cleaner",
        "Swamp Drain Cleaner",
        "Marsh Reclaimer",
        "Mud Pit Digger",
        "Clay Pit Mud Worker",
        "Brick Kiln Ash Handler",
        "Kiln Soot Cleaner",
        "Smokehouse Cleaner",
        "Meat Curing Shed Cleaner",
        "Salt Brine Waste Handler",
        "Fermentation Vat Cleaner",
        "Brewery Waste Cleaner",
        "Distillery Slop Handler",
        "Wine Press Waste Worker",
        "Market Sludge Cleaner",
        "Public Square Waste Picker",
        "Road Mud Scraper",
        "Animal Trafficking Waste Cleaner",
        "Livestock Carcass Hauler",
        "Plague Cart Driver",
        "Execution Site Cleaner",
        "Battlefield Cleanup Worker",
        "Charred Remains Collector",
        "Rotting Cargo Inspector",
        "Dockside Slime Cleaner",
        "Urban Filth Collector"

        ]
        # for pursuer workers
        pursuer_jobs=[
            "Hunter",
            "Fisherman",
            "Scavenger",
            "Trapper",
            "Miner",
            "Prospector",
            "Lumberjack",
            "Herder",
            "Falconer",
            "Poacher",
            "Ice Cutter",
            "Hitman",
            "Scout",
            "Explorer",
            "Tester",
            "Collector",
            "Recruiter"
        ]
        # for trained workers
        trained_jobs=[
            "Teacher",
            "Tutor",
        "Physician",
        "Surgeon",
        "Barber Surgeon",
        "Apothecary",
        "Herbalist",
        "Midwife",
        "Bonesetter",
        "Feldsher",
        "Hospital Physician",
        "Naval Surgeon",
        "Military Surgeon",
        "Dental Extractor",
        "Oculist",
        "Plague Doctor",
        "Notary",
        "Scribe",
        "Court Clerk",
        "Advocate",
        "Tax Collector",
        "Record Keeper",
        "Printer",
        "Typesetter",
        "Engraver",
        "Woodcut Artist",
        "Bookbinder",
        "Proofreader",
        "Press Operator",
        "Ink Maker",
        "Map Printer",
        "Publishing Clerk",
        "Blacksmith",
        "Goldsmith",
        "Silversmith",
        "Armourer",
        "Bladesmith",
        "Gunsmith",
        "Locksmith",
        "Toolmaker",
        "Cutler",
        "Metallurgist",
        "Refinery Master",
        "Coin Minter",
        "Die Engraver",
        "Bell Founder",
        "Cannon Founder",
        "Jeweler Enameller",
        "Chain Maker",
        "Wire Drawer",
        "Sword Polisher",
        "Assayer",
        "Carpenter",
        "Shipwright",
        "Cabinetmaker",
        "Wheelwright",
        "Cooper Master",
        "Luthier",
        "Bow Maker",
        "Ship Carpenter",
        "Stair Builder",
        "Furniture Maker",
        "Pattern Maker",
        "Barrel Stave Cutter",
        "Mast Maker",
        "Wood Carver",
        "Mason",
        "Stone Carver",
        "Builder",
        "Bricklayer",
        "Lime Burner",
        "Plasterer",
        "Stonemason Cutter",
        "Weaver",
        "Dyer",
        "Pattern Dyer",
        "Spinner",
        "Tailor",
        "Draper",
        "Embroiderer",
        "Lace Maker",
        "Navigator",
        "Cartographer",
        "Maritime Pilot",
        "River Pilot",
        "Sail Maker",
        "Alchemist",
        "Natural Philosopher",
        "Astronomer",
        "Mathematician",
        "Brewer",
        "Distiller",
        "Cheesemaker",
        "Baker",
        "Confectioner",
        "Butcher",
        "Smokehouse Master",
        "Bookkeeper",
        "Guild Treasurer"

        ]
        # for traders
        trades=[
            "in Spices",
            "in Undyed Textile",
            "in Hide",
            "in Precious Metals",
            "in Liquor",
            "in Fuel",
            "in Timber",
            "in Paving Material",
            "in Slaves",
            "in Second-Hand",
            "in Furniture",
            "in Grain",
            "in Salt",
            "in Dry Meat",
            "in Cheese",
            "in Oil",
            "in Leather Goods",
            "in Metal Tools",
            "in Ceramics",
            "in Glassware",
            "in Hemp",
            "in Precious Stones",
            "in Dyed Textiles",
            "in Black Goods"
        ]
        # for business owners
        businesses = [
        "(Grain)",
        "(Salt)",
        "(Wine)",
        "(Beer)",
        "(Alehouse)",
        "(Bakery)",
        "(Butchery)",
        "(Fish Market)",
        "(Cheese)",
        "(Livestock Market)",
        "(Spices)",
        "(Olive Oil)",
        "(Honey)",
        "(Vinegar)",
        "(Dried Fruit)",
        "(Grain Mill)",
        "(Smokehouse)",
        "(Salted Fish)",
        "(Dairy)",
        "(Cookhouse)",

        "(Wool)",
        "(Silk)",
        "(Linen)",
        "(Cotton)",
        "(Dye Works)",
        "(Spinning House)",
        "(Weaving Workshop)",
        "(Fulling Mill)",
        "(Tailoring)",
        "(Cloth Market)",
        "(Drapery)",
        "(Tannery)",
        "(Shoemaking)",
        "(Ropewalk)",
        "(Sailcloth)",
        "(Embroidery)",
        "(Lace)",
        "(Hat Making)",
        "(Wig Making)",
        "(Fur Trade)",

        "(Blacksmithy)",
        "(Ironworks)",
        "(Copperworks)",
        "(Silverworks)",
        "(Goldsmithy)",
        "(Foundry)",
        "(Armory)",
        "(Cutlery Workshop)",
        "(Bell Foundry)",
        "(Cannon Foundry)",
        "(Nail Forge)",
        "(Horseshoe Forge)",
        "(Toolmaking)",
        "(Smelter)",
        "(Mint)",

        "(Masonry)",
        "(Quarry)",
        "(Brickworks)",
        "(Lime Kiln)",
        "(Timber Yard)",
        "(Carpentry)",
        "(Joinery)",
        "(Wheelwright Shop)",
        "(Cooperage)",
        "(Glassworks)",
        "(Tileworks)",
        "(Thatch Supply)",
        "(Roadworks)",
        "(Bridgeworks)",
        "(Canal Works)",

        "(Market Hall)",
        "(Trading Post)",
        "(Fairground)",
        "(Guildhall)",
        "(Banking House)",
        "(Money Changer)",
        "(Pawnshop)",
        "(Toll Station)",
        "(Customs House)",
        "(Tax Farm)",
        "(Import House)",
        "(Export House)",
        "(Shipping House)",
        "(Insurance)",
        "(Brokerage House)",

        "(Port)",
        "(Dockyard)",
        "(Shipyard)",
        "(Ferry Crossing)",
        "(Caravanserai)",
        "(Stables)",
        "(Horse Trading)",
        "(Wagon Yard)",
        "(Road Station)",
        "(Harbor)",
        "(Warehouse)",
        "(Granary)",
        "(Cartage)",
        "(Lighterage)",
        "(Navigation School)",

        "(Farm Estate)",
        "(Vineyard)",
        "(Orchard)",
        "(Olive Grove)",
        "(Pasture)",
        "(Sheepfold)",
        "(Cattle Ranch)",
        "(Pig Farm)",
        "(Mill)",
        "(Watermill)",
        "(Windmill)",
        "(Saltworks)",
        "(Fishery)",
        "(Forestry)",
        "(Hunting Grounds)",

        "(Apothecary)",
        "(Barber Surgeon Shop)",
        "(Scribe Shop)",
        "(Printing Press)",
        "(Bookbindery)",
        "(Bookseller)",
        "(Notary Office)",
        "(Legal Office)",
        "(Surveying Office)",
        "(Cartography Workshop)",
        "(Instrument Maker)",
        "(Clockmaker)",
        "(Glassblower Shop)",
        "(Pottery)",
        "(Candleworks)",
        "(Soapworks)",
        "(Perfume Workshop)",
        "(Inkworks)",
        "(Paper Mill)",
        "(Dyehouse)",

        "(University)",
        "(Monastery Workshop)",
        "(Cathedral Workshop)",
        "(Hospital)",
        "(Almshouse)",
        "(Orphanage)",
        "(Market Regulator Office)",
        "(Guild)",
        "(Town Hall)",
        "(Court)",
        "(Prison)",
        "(Guardhouse)",
        "(Watchtower)",
        "(Customs Checkpoint)",
        "(Fair Charter Office)"
    ] # 
        # The rest doesnt have subjobs


        # The probability lists are [Adult male, Minor male, Female, Jobs]
        categories={
            "Foreign Visitor":{"Castaway":[10,5,5],"Criminal":[40,15,10],"Non-touristic Foreigner":[70,55,50],"Tourist":[100,100,100]},
            "Unidentified":{"Dishonored":[15,30,10],"Orphaned":[0,80,0], "Paperless":[100,100,100]},
            "Slave":{"Work Slave":[40,30,10], "Contracted Slave":[80,70,65],"House Slave":[100,100,100]},
            "Free Laborer":{"Muck worker":[20,20,10],"Industry Laborer":[40,40,60],"Peasant":[80,90,95],"Resource Gatherer":[95,98,97],"Trained":[100,100,100]},
            "Merchant":{"Farmer":[45,45,70],"Trader":[75,75,80],"Sailor":[85,85,85],"Business Owner":[95,95,99],"Large-Scale Trader":[100,100,1]},
            "Lower Clergy":{"Altar Assistant":[5,30,0],"Apprentice":[45,60,0],"Nun":[0,0,100],"Sexton":[80,95,0],"Vicar":[100,100,0]},
            "Military":{"Nurse":[0,5,80],"Medic":[5,10,99],"Officer":[30,20,0],"Guard":[40,30,0],"Agent":[79,90,0],
            "Strategist":[84,91,100],"Royal Guard":[94,94,0],"Knight":[99,95,0],"Commander":[100,100,0]},
            "Aristocrat":{"Untitled":[50,50,65],"Baron":[74,74,89],"Knight":[89,89,0],"Count":[94,94,98],"Duke":[95,95,99],"Court Member":[100,100,100]},
            "Upper Clergy":{"Priest":[80,15,0],"Curate":[93,0,0],"Scholar":[98,50,15],"Saint":[100,100,100]}
        }
        
        
        subjob=""
        job= "Unknown"
        num= randint(0, 100)

        if gender[5]=="man":
            z=0
        elif gender[5]=="boy":
            z=1
        else:
            z=2
        start=1
        x=randint(1,100)
        r=randint(1,10)  # Extra Percentage
        if Geno=="He":
            o=randint(1,2)
            if o==1 or age<17 or not injection_activated:
                if status!="Lower Clergy" and status!="Slave":
                    if age<6:
                        job="Unemployed"
                    elif (age>5 and (networth=="poverty" or networth=="extreme poverty")) or (age>=18 and age<=25 and r<=8 and (networth=="unreliable comfort" or networth=="comfort")) or (age>=18 and age<=25 and r<=2 and (networth=="wealth" or networth=="great wealth")) or (age>25):
                        for i in categories[status]:
                            if x<=categories[status][i][z] and x>=start:
                                job=i
                                break
                    else:
                        job="Student"
                else:
                    if age<5:
                        job="Unemployed"
                    else:
                        for i in categories[status]:
                                if x<=categories[status][i][z] and x>=start:
                                    job=i
                                    break
            else:
                job=dad["Basic Info"]["Job"]
        else:
            o=randint(1,2)
            if o==1 or age<17 or not injection_activated:
                if status!="Lower Clergy" and status!="Slave":
                    if age<6:
                        job="Unemployed"
                    elif (age>5 and (networth=="poverty" or networth=="extreme poverty")) or (age>=18 and age<=22 and r<=8 and (networth=="unreliable comfort" or networth=="comfort")) or (age>=18 and age<=22 and r<=2 and (networth=="wealth" or networth=="great wealth")) or (age>22):
                        if networth=="poverty" or networth=="extreme poverty":
                            for i in categories[status]:
                                if x<=categories[status][i][z] and x>=start:
                                    job=i
                                    break
                        elif networth=="unreliable comfort" or networth=="comfort":
                            y=randint(1,2)
                            if y==2:
                                job="Homemaker"
                            else:
                                for i in categories[status]:
                                    if x<=categories[status][i][z] and x>=start:
                                        job=i
                                        break
                        else:
                            job="Homemaker"
                    else:
                        job="Student"
                else:
                    if age<5:
                        job="Unemployed"
                    else:
                        for i in categories[status]:
                                        if x<=categories[status][i][z] and x>=start:
                                            job=i
                                            break
            else:
                job=mom["Basic Info"]["Job"]
        
        character_code["Basic Info"]["Job"]=job

        
        if job=="Castaway" or job=="Criminal":
            subjob=criminal_jobs[randint(0,len(criminal_jobs)-1)]
        elif job=="Industry Laborer":
            subjob=industry_jobs[randint(0,len(industry_jobs)-1)]
        elif job=="Non-touristic Foreigner" or status=="Unidentified":
            x=randint(1,10)
            if x<=6:
                subjob=odd_jobs[randint(0,len(odd_jobs)-1)]
        elif job=="Work Slave":
            subjob=workslave_jobs[randint(0,len(workslave_jobs)-1)]
        elif job=="Contracted Slave":
            subjob=contractedslave_jobs[randint(0,len(contractedslave_jobs)-1)]
        elif job=="Show Worker":
            subjob=showslave_jobs[randint(0,len(showslave_jobs)-1)]
        elif job=="House Slave":
            subjob=houseslave_jobs[randint(0,len(houseslave_jobs)-1)]
        elif job=="Muck Worker":
            subjob=muck_jobs[randint(0,len(muck_jobs)-1)]
        elif job=="Resource Gatherer":
            subjob=pursuer_jobs[randint(0,len(pursuer_jobs)-1)]
        elif job=="Trained":
            subjob=trained_jobs[randint(0,len(trained_jobs)-1)]
        elif job=="Trader" or job=="Large-Scale Trader":
            subjob=trades[randint(0,len(trades)-1)]
        elif job=="Business Owner":
            subjob=businesses[randint(0,len(businesses)-1)]

        if injection_activated:
            if job==dad["Basic Info"]["Job"]:
                o=randint(1,2)
                if o==1:
                    subjob=dad["Basic Info"]["Subjob"]
            elif job==mom["Basic Info"]["Job"]:
                o=randint(1,2)
                if o==1:
                    subjob=mom["Basic Info"]["Subjob"]
        
        character_code["Basic Info"]["Subjob"]=subjob

            

        
        
        num= randint(0,100)
        o=randint(0,2)
        if o==2 or not injection_activated:
            if num<85:
                religion= "Catholicism"
            elif num<95:
                religion= "Eastern Orthodox Christianity"
            elif num<93:
                religion= "Islam"
            elif num<94:
                religion= "Judaism"
            else:
                religion= "Paganism"
        else:
            if o==1:
                religion=dad["Basic Info"]["Religion"]
            else:
                religion=mom["Basic Info"]["Religion"]
        
        political_affiliations= [
            "Feudalism", "Imperial Centralism", "Communalism", "Theocracism"
        ]
        o=randint(0,2)
        if o==2 or not injection_activated:
            political_affiliation= random.choice(political_affiliations)
        else:
            if o==1:
                political_affiliation=dad["Basic Info"]["Political Affiliation"]
            else:
                political_affiliation=mom["Basic Info"]["Political Affiliation"]
        character_code["Basic Info"]["Religion"]=religion
        character_code["Basic Info"]["Political Affiliation"]=political_affiliation
        

        if personality_stats[("Lawful","Chaotic")]>5:
            lawfulness="Lawful"
        elif personality_stats[("Lawful","Chaotic")]<3:
            lawfulness="Chaotic"
        else:
            lawfulness="Neutral"
        if personality_stats[("Good","Evil")]>5:
            goodness="Good"
        elif personality_stats[("Good","Evil")]<3:
            goodness="Evil"
        else:
            goodness="Neutral"
        alignment= lawfulness+" "+goodness
        if alignment=="Neutral Neutral":
            alignment="True Neutral"
        
        
        num=randint(0,100)
        if num<44:
            bt_stem= "O"
        elif num<85:
            bt_stem= "A"
        elif num<95:
            bt_stem= "B"
        else:
            bt_stem= "AB"
        num = randint(0,100)
        if num<85:
            bt_value = "+"
        else:
            bt_value = "-"
        
        if injection_activated:
            o=randint(0,1)
            if o==1:
                bt_stem=dad["Basic Info"]["Blood Type"]["Stem"]
            else:
                bt_stem=mom["Basic Info"]["Blood Type"]["Stem"]
            
            o=randint(0,1)
            if o==1:
                bt_stem=dad["Basic Info"]["Blood Type"]["Value"]
            else:
                bt_stem=mom["Basic Info"]["Blood Type"]["Value"]
            
        else:
            inject_i+=2

        blood_type= bt_stem+bt_value
        character_code["Basic Info"]["Blood Type"]={"Stem":bt_stem, "Value":bt_value}

        months=["January","February","March","April","May","June","July","August","September","October","November","December"]
        month_i=randint(0,len(months)-1)
        if (month_i%2==0 and month_i<8) or (month_i%2!=0 and month_i>=8):
            day=randint(1,30)
        else:
            day=randint(1,31)
        month=months[month_i]
        if day==1 or day==21 or day==31:
            day= str(day)+"st"
        elif day==2 or day==22:
            day= str(day)+"nd"
        elif day==3 or day==23:
            day= str(day)+"rd"
        else:
            day= str(day)+"th"

        if is_dead:
            birthyear= 1100-current_age
        else:
            birthyear= 1100-age

        birthdate= month+" "+day+" "+str(birthyear)



        # Representations
        colors = [
            "Red", "Blue", "Green", "Yellow", "Orange", "Purple", "Pink", "Brown", "Black", "White",
            "Gray", "Cyan", "Magenta", "Lime", "Teal", "Navy", "Maroon", "Olive", "Silver", "Gold",
            "Beige", "Coral", "Peach", "Lavender", "Violet", "Indigo", "Turquoise", "Mint", "Salmon", "Plum",
            "Ivory", "Charcoal", "Crimson", "Scarlet", "Emerald", "Jade", "Ruby", "Sapphire", "Amber", "Mustard",
            "Chocolate", "Tan", "Khaki", "Rose", "Burgundy", "Lilac", "Periwinkle", "Aquamarine", "Sky Blue", "Royal Blue",
            "Midnight Blue", "Slate", "Steel Blue", "Denim", "Forest Green", "Sea Green", "Moss Green", "Chartreuse", "Lemon", "Honeydew",
            "Apricot", "Blush", "Fuchsia", "Hot Pink", "Bubblegum Pink", "Cerulean", "Cobalt Blue", "Azure", "Powder Blue", "Ice Blue",
            "Light Gray", "Dark Gray", "Onyx", "Jet Black", "Eggshell", "Snow", "Cream", "Canary Yellow", "Sunglow", "Firebrick",
            "Brick Red", "Rust", "Copper", "Bronze", "Pewter", "Mahogany", "Chestnut", "Sand", "Taupe", "Slate Gray",
            "Gunmetal", "Pine Green", "Fern Green", "Kelly Green", "Neon Green", "Electric Blue", "Neon Pink", "Deep Purple", "Orchid", "Mulberry"
        ]
        color = colors[randint(0,99)]
        planets = ["Sun", "Mercury", "Venus", "Earth", "Moon","Mars", "Jupiter", "Saturn", "Uranus","Neptune","Ceres","Pluto", "Haumea", "Makemake","Eris"]
        celestial_body = planets[randint(0,13)]
        days_of_week= [
            "Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"
        ]
        day_of_week= random.choice(days_of_week)
        animals = [
            "Lion", "Tiger", "Elephant", "Giraffe", "Zebra",
            "Monkey", "Gorilla", "Panda", "Kangaroo", "Koala",
            "Dolphin", "Whale", "Shark", "Octopus", "Penguin",
            "Eagle", "Owl", "Parrot", "Flamingo", "Peacock",
            "Wolf", "Fox", "Bear", "Polar Bear", "Deer",
            "Moose", "Rabbit", "Hare", "Squirrel", "Hedgehog",
            "Bat", "Horse", "Dog", "Cat", "Cow",
            "Sheep", "Goat", "Pig", "Chicken", "Duck",
            "Goose", "Turkey", "Crocodile", "Alligator", "Snake",
            "Turtle", "Frog", "Salamander", "Butterfly", "Bee"
        ]
        animal=random.choice(animals)

        ### APPEARANCE
        
        ## Regional character_code
        fictional_a_genes = {
            "face shape": ["square","rectangular","inverted trapezoid", "diamond", "angular oval", "inverted triangle", "angular square"],
            "eye shape": ["diamond", "inverted triangle", "triangle"],
            "male body shape" :["broad rectangle", "square", "inverted trapezoid", "barrel", "diamond"],
            "female body shape" : ["triangle", "trapezoid", "rectangle", "square", "soft hourglass"],
            "skin tone":["grayish pale","grayish beige","grayish fair", "grayish orangy", "grayish lightly tanned", "grayish tanned"],
            "hair shape":["straight","smooth", "flowy", "undulated", "wavy", "very wavy"],
            "regional physical quirks": ["birthmark on back", "birthmark on neck",
                                         "birthmark on shoulder", "birthmark on hand", "birthmark on leg", "birthmark on arm", "birthmark on face",
                                         "birthmark on chest", "birthmark on foot"],
            "eye color":[
                            "Black",
                            "Very dark red",
                            "Near-black red",
                            "Deep maroon",
                            "Dark maroon",
                            "Strong maroon",
                            "Muted dark red",
                            "Medium dark red",
                            "Deep red",
                            "Bright dark red",
                            "Very dark brown-black",
                            "Near-black brown",
                            "Deep brown",
                            "Dark brown",
                            "Brown",
                            "Warm brown",
                            "Muted medium brown",
                            "Medium brown",
                            "Red",
                            "Red-orange tint",
                            "Warm red",
                            "Deep warm red",
                            "Reddish brown transition",
                            "Burnt red",
                            "Dark brick red",
                            "Earthy red-brown",
                            "Light brown-red",
                            "Deep oxblood",
                            "Burnt garnet",
                            "Dark rust-red",
                            "Brick ember",
                            "Muted bloodwood",
                            "Warm oxblood",
                            "Dark cinnamon red",
                            "red clay",
                            "Maroon terracotta",
                            "Center-red brown",
                            "beige"
                        ],
            "hair color" : [
                            "Espresso brown",
                            "Coffee brown",
                            "Chocolate brown",
                            "Chestnut brown",
                            "Amber brown",
                            "Dark cocoa brown",
                            "Mahogany brown",
                            "Dark auburn",
                            "Copper brown",
                            "Golden brown",
                            "Honey bronze",
                            "Burnished gold brown",
                            "Spiced copper",
                            "Burnt sienna",
                            "Dark ginger brown",
                            "Spiced rust",
                            "Deep copper",
                            "Brunet mix",
                            "Auburn mix",
                            "Golden brown mix",
                            "Dark auburn mix",
                            "Honey bronze mix",
                            "Deep brunet mix"
                        ]
        }
        fictional_b_genes = {
            "face shape": ["oval","inverted triangle","diamond", "heart"],
            "eye shape": ["spiked", "inverted spiked", "double-spiked"],
            "male body shape" :["narrow rectangle", "rectangle", "inverted trapezoid", "v"],
            "female body shape" : ["narrow hourglass", "narrow rectangle", "rectangle", "v"],
            "skin tone":["grayish pale","grayish beige","grayish fair", "grayish lightly tanned"],
            "hair shape":["straight","fluffy", "flowy", "kinking"],
            "regional physical quirks":["granthis plexus","qaslani plexus","appois plexus","pinimy plexus","matz plexus","nayald plexus",
                                        "delire plexus","qarney plexus","parrel plexus","rime plexus","lihore plexus","bilt blexus",
                                        "hel plexus","kishol plexus","sadade plexus","avire plexus"],
            "eye color":["Olive",
                        "Dark Olive",
                        "Olive Green",
                        "Yellow-Green",
                        "Lime Green",
                        "Hazel Green",
                        "Olive Hazel",
                        "Moss Green",
                        "Forest Green",
                        "Khaki",
                        "Hazel",
                        "Beige",
                        "Tan"],
            "hair color":["Dirty Blond",
                            "Dark Blond",
                            "Medium Blond",
                            "Light Blond",
                            "Platinum Blond",
                            "Dark Ash Blonde",
                            "Beige Blond",
                            "Golden Blond",
                            "Light Gold Blond",
                            "Dirty blond mix",
                            "Dark blond mix",
                            "Blond mix",
                            "Golden blond mix"]
        }
        fictional_c_genes = {
            "face shape": ["oval", "round", "soft oval"],
            "eye shape": ["rectangle", "square"],
            "male body shape":["round","narrow rectangle","pear"],
            "female body shape":["round","narrow rectangle","pear"],
            "skin tone":["beige","lightly tanned", "tanned","heavily tanned","rosy"],
            "hair shape":["wavy","curly","rippled","undulating"],
            "regional physical quirks":["pronounced nose bridge"],
            "eye color":[
                            "Chestnut brown",
                            "Warm brown",
                            "Milk chocolate brown",
                            "Caramel brown",
                            "Honey brown",
                            "Taupe brown",
                            "Mushroom brown",
                            "Light taupe",
                            "Sand",
                            "Dark beige",
                            "Beige",
                            "Medium brown",
                            "Light brown"
                        ],
            "hair color":["Reddish brown",
                            "Warm brown",
                            "Auburn brown",
                            "Soft brown",
                            "Medium brown",
                            "Chestnut brown",
                            "Reddish brown mix",
                            "Brown mix",
                            "Auburn mix",
                            "Chestnut brown mix"]
        }
        fictional_d_genes = {
            "face shape":["rectangle","square","soft rectangle"],
            "eye shape":["teardrop","inverted teardrop","oval"],
            "male body shape":["rectangle","inverted triangle","inverted trapezoid"],
            "female body shape":["rectangle","soft hourglass","inverted trapezoid","hourglass"],
            "skin tone":["beige","lightly tanned","tanned","heavily tanned"],
            "hair shape":["straight","pin-straight"],
            "regional physical quirks":["dimples"],
            "eye color":["Olive ochre",
                            "Khaki",
                            "Dark khaki",
                            "Tan",
                            "Light tan",
                            "Olive yellow",
                            "Muted mustard",
                            "Mustard yellow",
                            "Golden yellow",
                            "Soft yellow",
                            "Sand tan",
                            "Buff",
                            "Wheat",
                            "Pale gold",
                            "Soft yellow"],
            "hair color":[
                            "Platinum blonde",
                            "Icy ash blonde",
                            "Silver ash blonde",
                            "Light ash blonde",
                            "Ash blonde",
                            "Dark ash blonde",
                            "Light ash brown",
                            "Light brown",
                            "Very light brown",
                            "Platinum blond mix",
                            "Ash blond mix",
                            "Dark ash blond mix",
                            "Light brown mix"
                        ]
        }

        other_genes={
            "face shape":["oval", "round", "square", "rectangle", "diamond",
                        "heart", "triangular", "oblong", "pear", "inverted triangle"],
            "eye shape":["oval","inverted triangle","triangle","halfmoon","inverted halfmoon","almond","round","cat","inverted cat","crescent","inverted crescent",
                        "diamond","teardrop","inverted teardrop","heart","rectangle","square","spiked","inverted spiked","double-spiked","inverted heart"],
            "male body shape":["inverted triangle", "rectangle", "triangle", "trapezoid", "oval",
                                "diamond", "round", "broad rectangle", "narrow triangle", "soft triangle"],
            "female body shape":["hourglass", "pear", "inverted triangle", "rectangle", "triangle",
                                "round", "diamond",
                                "petite hourglass", "long rectangle", "short rectangle", "soft rectangle", "broad triangle"],
            "skin tone":["very pale", "pale", "beige", "lightly tanned", "tanned",
                        "heavily tanned", "rosy", "grayish pale", "grayish beige",
                        "grayish tanned", "orangy", "reddish","golden","light golden","red"],
            "hair shape":["straight", "wavy", "curly", "coily", "kinking",
                        "fluffy", "flowy", "coarse", "undulated", "frizzy","very curly"],
            "regional physical quirks":[""],
            "eye color":["sky blue", "ice blue", "pale blue", "steel blue", "cornflower blue",
                        "azure blue", "sapphire blue", "cerulean blue", "baby blue", "deep blue",
                        "dark brown", "chocolate brown", "hazel brown", "amber brown", "walnut brown",
                        "coffee brown", "mocha brown", "mahogany brown", "cinnamon brown", "burnt sienna",
                        "black", "jet black", "ebony black", "coal black", "onyx black",
                        "ruby red", "crimson red", "scarlet red", "burgundy red", "garnet red",
                        "olive green", "dark olive", "light olive", "yellow olive", "brown olive",
                        "sea blue", "ocean blue", "teal blue", "stormy blue", "midnight blue",
                        "honey brown", "caramel brown", "toffee brown", "tan brown", "sable brown",
                        "charcoal black", "graphite black", "inky black", "pitch black", "jet ebony",
                        "rose red", "tomato red", "firebrick red", "claret red", "cherry red",
                        "greenish olive", "dusky olive", "moss olive", "earth olive", "soft olive",
                        "powder blue", "iceberg blue", "periwinkle blue", "glacier blue", "denim blue",
                        "maple brown", "mahogany brown", "espresso brown", "bronze brown", "deep chestnut",
                        "night black", "velvet black", "shadow black", "matte black", "coalstone black",
                        "wine red", "blood red", "poppy red", "carmine red", "brick red",
                        "pale olive", "light moss", "green bronze", "forest olive", "khaki olive",
                        "bright blue", "electric blue", "royal blue", "cobalt blue", "indigo blue",
                        "almond brown", "fawn brown", "rust brown", "copper brown", "ochre brown",
                        "soft black", "deep graphite", "ebony stone", "black pearl", "tar black",
                        "dark ruby", "deep garnet", "rusty red", "mahogany red", "sienna red",
                        "olive brown", "muted olive", "sage olive", "dark khaki", "olive beige"],
            "hair color":["light brown", "medium brown", "dark brown", "very dark brown", "chestnut brown",
                        "mahogany brown", "warm brown", "cool brown", "golden brown", "ash brown",
                        "reddish brown", "copper brown", "chocolate brown", "espresso brown", "coffee brown",
                        "nut brown", "hazel brown", "mocha brown", "walnut brown", "burnt sienna brown",
                        "dark ginger", "medium ginger", "light ginger", "auburn", "copper red",
                        "dark strawberry blond", "light auburn", "red-brown", "ginger brown", "caramel brown",
                        "dark dirty blond", "dark sandy blond", "dark beige blond", "dark honey blond", "dark golden blond",
                        "dark straw blond", "medium blond", "dark blond", "dark ash blond", "dark platinum blond",
                        "dark flaxen blond", "dark butter blond", "light golden brown", "dark golden brown", "sun-kissed brown",
                        "bronze brown", "reddish blond", "mahogany blond", "warm ginger blond", "coppery blond",
                        "champagne blond", "ivory blond", "cream blond", "peach blond", "golden ginger",
                        "caramel blond", "light caramel", "medium caramel", "dark caramel", "honey brown",
                        "auburn brown", "cinnamon brown", "rust brown", "red-brown mix", "ginger mix",
                        "dark chocolate brown", "milk chocolate brown", "cocoa brown", "espresso mix", "mocha mix",
                        "soft brown", "velvet brown", "matte brown", "burnt brown", "toffee brown",
                        "copper brown blend", "mahogany blend", "reddish brown blend", "sunlit brown", "shadow brown",
                        "dark flax blond", "pale golden blond", "golden straw", "soft straw", "light ginger blond",
                        "medium ginger blond", "dark ginger blond", "auburn blond", "strawberry brown", "light chestnut",
                        "medium chestnut", "dark chestnut", "mahogany chestnut", "copper chestnut",
                        "caramel chestnut", "reddish chestnut", "golden chestnut", "ashy brown", "ashy blond",
                        "golden ginger", "burnt ginger", "honey ginger", "light honey brown", "dark honey brown",
                        "sandy ginger", "soft ginger", "medium honey blond", "coppery brown"]
        }


        origin_to_genes = {
            "Fictional Country A": fictional_a_genes,
            "Fictional Country C": fictional_b_genes,
            "Fictional Country B": fictional_c_genes,
            "Fictional Country D": fictional_d_genes,
            "Unidentified Country":other_genes,
        }

        source_genes=origin_to_genes[origin]

        if injection_activated:
            o=randint(0,1)
            if o==1:
                face_shape=dad["Appearance"]["Face Shape"]
            else:
                face_shape=mom["Appearance"]["Face Shape"]
        else:
            face_shape=source_genes["face shape"][randint(0,len(source_genes["face shape"])-1)]
        

        character_code["Appearance"]["Face Shape"]=face_shape
        face_shape_characteristics = [
            "high cheekbones", "low cheekbones", "a wide jawline", "a narrow jawline", "a pointed chin",
            "a rounded chin", "a broad forehead", "a narrow forehead", "a prominent brow ridge", "a flat forehead",
            "a sharp jawline", "a soft jawline", "full cheeks", "hollow cheeks", "a long face length",
            "a short face length", "angular features", "soft features", "wide-set eyes", "close-set eyes",
            "prominent cheekbones", "subtle cheekbones", "a straight hairline", "a widow's peak hairline", "an asymmetrical jaw",
            "a symmetrical jaw", "a sloping forehead", "an upright forehead", "a protruding chin", "a recessed chin",
            "wide temples", "narrow temples", "sharp cheek hollows", "soft cheek hollows", "a tall forehead",
            "a short forehead", "a square chin", "a tapered chin", "wide face width", "narrow face width",
            "a long jawline", "a short jawline", "a curved jawline", "a flat jawline", "a rounded hairline",
            "an angular hairline", "a wide mouth", "a narrow mouth", "thin lips", "full lips",
            "deep eye sockets", "shallow eye sockets", "a high nose bridge", "a low nose bridge", "a broad nose",
            "a narrow nose", "prominent ears", "small ears", "a forward-set chin", "a backward-set chin",
            "a defined philtrum", "a short philtrum", "a strong cheek structure", "a delicate cheek structure", "a flat midface",
            "a projected midface", "broad cheek width", "narrow cheek width", "deep nasolabial folds", "shallow nasolabial folds",
            "a short distance between nose and mouth", "a long distance between nose and mouth", "a short distance between eyes",
            "a long distance between eyes", "high facial symmetry", "mild facial asymmetry", "sunken cheeks",
            "plump cheeks", "a soft jaw corner", "a sharp jaw corner", "a rectangular jaw outline", "a rounded jaw outline",
            "a slightly concave profile", "a slightly convex profile", "a straight profile", "a broad lower face", "a narrow lower face",
            "a broad upper face", "a narrow upper face", "an elongated chin", "a short chin", "a fleshy chin",
            "a bony chin", "a sloped jawline", "a horizontal jawline", "pronounced temples", "flat temples",
            "a low hairline", "a high hairline", "full lower cheeks", "hollow lower cheeks", "a well-defined zygomatic arch"
        ]
        
        o=randint(0,2)
        if o==2 or not injection_activated:
            face_shape_characteristic=face_shape_characteristics[randint(1,len(face_shape_characteristics)-1)]
        else:
            if o==1:
                face_shape_characteristic=dad["Appearance"]["Face Shape Characteristic"]
            else:
                face_shape_characteristic=mom["Appearance"]["Face Shape Characteristic"]
        
        character_code["Appearance"]["Face Shape Characteristic"]=face_shape_characteristic
        
        skin_quirks = [
            "freckles", "moles", "birthmarks", "hyperpigmentation spots", "hypopigmentation spots",
            "a rosacea", "red patches", "pink undertones", "yellow undertones", "olive undertones",
            "blue undertones", "greenish undertones", "a patchy skin tone", "an uneven tone", "a pale skin",
            "a dark skin", "a medium skin", "a very fair skin", "a porcelain skin",
            "a peachy tone", "a bronze tone", "an ashy tone", "a sallow tone", "a ruddy complexion",
            "an oily t-zone", "dry cheeks", "a combination skin", "sensitive areas around eyes", "sensitive around mouth",
            "a tendency to get acne", "acne scars", "pitted acne marks", "closed comedones", "open comedones",
            "blackheads", "whiteheads", "a tendency to get milia", "sebaceous filaments", "visible pores",
            "tight pores", "enlarged pores", "small pores", "a coarse texture", "a smooth texture",
            "a soft texture", "rough patches", "bumpy skin", "grainy skin", "flaky skin",
            "peeling skin", "scaly skin", "an oily sheen", "a sticky feeling", "a dry flakiness",
            "a chalky appearance", "a velvety feel", "a silky feel", "a supple skin", "a firm skin",
            "a loose skin", "stretch marks", "scar tissue", "keloid scars", "hypopigmented scars",
            "hyperpigmented scars", "red scars", "pink scars", "brown scars", "purple scars",
            "healing spots", "scabbing", "crusting", "a hyperkeratosis", "a keratosis pilaris",
            "a chapped skin", "a cracked skin", "a blotchy redness", "flushes easily", "a tendency to get sunburnt",
            "tans easily", "sun spots", "freckled areas after sun exposure", "pigmented lesions", "age spots (not wrinkles)",
            "vitiligo patches", "albinism patches", "a mottled skin", "skin with veins showing", "visible capillaries",
            "spider veins", "blotchy veins", "cold-induced redness", "heat-induced redness", "a sweat-prone skin",
            "perspiration marks", "a sticky sweat", "an oily sheen from sweat", "clogged pores from sweat", "sensitive to heat",
            "sensitive to cold", "chill bumps", "goosebumps easily", "a tendency to get hives", "an urticaria",
            "eczema patches", "psoriasis patches", "a dry eczema", "an oily eczema", "eczema flare spots",
            "itchy patches", "scratched spots", "irritated spots", "a allergic rash", "a contact dermatitis",
            "a chemical sensitivity", "a cosmetic sensitivity", "friction-induced redness", "chafing marks", "a rash after tight clothing",
            "a rash after jewelry", "a rash from metal", "a rash from fabric", "a rash from detergents", "a rash from skincare",
            "a hyperreactive skin", "a hyporeactive skin", "redness from emotions", "flushed cheeks", "blushing easily",
            "sensitive to cold wind", "windburned areas", "skin peeling after sun", "sun-kissed spots", "tan lines",
            "uneven tan", "patchy tan", "darkened elbows", "darkened knees", "darkened knuckles",
            "darkened inner thighs", "darkened underarms", "darkened neck", "pigmented lips", "uneven lip color",
            "chapped lips", "dry lips", "peeling lips", "blistered lips", "flaky lips",
            "sensitive lips", "a tendency to get cold sores", "a tendency to get fever blisters", "lip hyperpigmentation", "lip hypopigmentation",
            "chin redness", "chin bumps", "chin texture differences", "nose redness", "nose bumps", "nose oiliness",
            "nose blackheads", "nose flakiness", "cheek redness", "cheek oiliness", "cheek dryness",
            "temple dryness", "temple oiliness", "forehead shine", "forehead dryness", "forehead bumps",
            "jawline oiliness", "jawline breakouts", "neck redness", "neck bumps", "neck dryness",
            "shoulder blemishes", "back acne", "back oiliness", "back dryness", "chest acne",
            "chest redness", "chest dryness", "arm dryness", "arm oiliness", "hand dryness",
            "hand redness", "hand callouses", "finger dryness", "finger oiliness", "nail bed redness",
            "toe redness", "foot dryness", "foot oiliness", "heel cracks", "cuticle dryness",
            "a sensitive scalp", "dandruff flakes", "scalp redness", "scalp bumps", "a tendency to get insect bites",
            "a tendency to get rashes from lotions", "a tendency to get rashes from perfumes", "a tendency to get allergic reactions", "skin reacting to temperature change",
            "skin reacting to humidity", "skin reacting to dryness", "skin reacting to wind", "skin reacting to sun",
            "skin reacting to water", "skin reacting to friction", "skin reacting to tight clothing", "skin reacting to wool",
            "skin reacting to synthetic fabrics", "skin reacting to harsh soaps", "skin reacting to chlorine", "skin reacting to salt water",
            "skin reacting to pool chemicals", "skin reacting to essential oils", "skin reacting to fragrance", "skin reacting to metals",
            "skin reacting to nickel", "skin reacting to copper", "skin reacting to gold", "skin reacting to silver",
            "skin reacting to detergents", "skin reacting to exfoliants", "skin reacting to harsh scrubs", "skin reacting to harsh treatments",
            "skin reacting to high humidity", "skin reacting to low humidity", "skin reacting to air conditioning", "skin reacting to heating",
            "skin reacting to pollution", "skin reacting to dust", "skin reacting to pollen", "skin reacting to smoke",
            "skin reacting to chemical fumes", "skin reacting to perfumes", "skin reacting to cosmetic preservatives", "skin reacting to makeup",
            "skin reacting to foundation", "skin reacting to concealer", "skin reacting to blush", "skin reacting to bronzer",
            "skin reacting to highlighter", "skin reacting to powder", "skin reacting to primer", "skin reacting to sunscreen",
            "skin reacting to SPF chemical filters", "skin reacting to SPF mineral filters", "skin reacting to retinol", "skin reacting to acids",
            "skin reacting to glycolic acid", "skin reacting to lactic acid", "skin reacting to salicylic acid", "skin reacting to AHAs",
            "skin reacting to BHAs", "skin reacting to vitamin C", "skin reacting to niacinamide", "skin reacting to peptides",
            "skin reacting to plant extracts", "skin reacting to oils", "skin reacting to shea butter", "skin reacting to coconut oil",
            "skin reacting to lanolin", "skin reacting to petrolatum", "skin reacting to silicone", "skin reacting to waxes",
            "skin reacting to dyes", "skin reacting to colorants", "skin reacting to artificial preservatives", "skin reacting to parabens",
            "skin reacting to sulfates", "skin reacting to surfactants", "skin reacting to detergents", "skin reacting to detergents residues",
            "skin reacting to water hardness", "skin reacting to soft water", "skin reacting to tap water", "skin reacting to mineral water",
            "skin reacting to fragrance-free products", "skin reacting to unscented products", "skin reacting to hypoallergenic products",
            "skin reacting to pH imbalance", "skin reacting to temperature extremes", "skin reacting to physical exfoliation",
            "skin reacting to chemical exfoliation", "skin reacting to microdermabrasion", "skin reacting to facial masks",
            "skin reacting to clay masks", "skin reacting to sheet masks", "skin reacting to peel-off masks", "skin reacting to mud masks",
            "skin reacting to charcoal masks", "skin reacting to enzymatic masks", "skin reacting to moisturizing masks", "skin reacting to hydrating masks",
            "skin reacting to overnight masks", "skin reacting to sleeping packs", "skin reacting to serums", "skin reacting to essences",
            "skin reacting to toners", "skin reacting to facial mists", "skin reacting to cold compresses", "skin reacting to warm compresses",
            "skin reacting to ice", "skin reacting to heat packs", "skin reacting to massage", "skin reacting to facial rollers",
            "skin reacting to gua sha", "skin reacting to cupping", "skin reacting to suction devices", "skin reacting to microneedling",
            "skin reacting to dermarolling", "skin reacting to LED therapy", "skin reacting to light therapy", "skin reacting to lasers",
            "skin reacting to chemical peels", "skin reacting to glycolic peels", "skin reacting to salicylic peels", "skin reacting to lactic peels",
            "skin reacting to enzymatic peels", "skin reacting to exfoliating acids", "skin reacting to exfoliating enzymes"
        ]
        
        o=randint(0,2)
        if o==2 or not injection_activated:
            skin_quirk=skin_quirks[randint(0,len(skin_quirks)-1)]
        else:
            if o==1:
                skin_quirk=dad["Appearance"]["Skin Quirk"]
            else:
                skin_quirk=mom["Appearance"]["Skin Quirk"]
        
        character_code["Appearance"]["Skin Quirk"]=skin_quirk
        
       
        if injection_activated:
            o=randint(0,1)
            if o==1:
                eye_shape=dad["Appearance"]["Eye Shape"]
            else:
                eye_shape=mom["Appearance"]["Eye Shape"]
        else:
            eye_shape=source_genes["eye shape"][randint(0,len(source_genes["eye shape"])-1)]
        character_code["Appearance"]["Eye Shape"]=eye_shape
        
        sizes=[
            "small", "medium", "big"
        ]
        eye_size=sizes[randint(0,2)]
        
        eye_chars = [
            "bright", "dull", "sparkling", "glassy", "watery",
            "teary", "bloodshot", "red-rimmed", "puffy", "swollen",
            "sunken", "deep-set", "protruding", "hollow", "shiny",
            "matte", "dark-circled", "pale-circled", "under-eye-bagged", "crepey under-eye",
            "heavy-lidded", "light-lidded", "droopy-lidded", "hooded", "tight-lidded",
            "loose-lidded", "folded-lidded", "single-lidded", "double-lidded", "triple-lidded",
            "prominent-creased", "subtle-creased", "no-creased", "visible-scleraed", "minimal-scleraed",
            "bright-scleraed", "yellowish-scleraed", "red-veined", "clear-veined", "spotted-scleraed",
            "large-iris", "small-iris", "round-iris", "oval-iris", "heterochromatic",
            "centrally heterochromatic", "sectorally heterochromatic", "variable-pupil-dilated", "constricted-pupiled", "unequally pupiled",
            "cat-eyed", "oval-pupiled", "round-pupiled", "upturned-outer-cornered", "downturned-outer-cornered",
            "sharp-inner-cornered", "rounded-inner-cornered", "wide-set", "close-set", "slightly-crossed",
            "lazy", "dominant", "expressive", "intense-gazed", "soft-gazed",
            "piercing-gazed", "dreamy-gazed", "alert", "tired", "sleepy",
            "frequently-blinking", "slow-blinking", "fast-blinking", "squinting", "narrowed",
            "easily-watering", "dry", "itchy", "light-sensitive", "wind-sensitive",
            "dust-sensitive", "smoke-sensitive", "reflective", "dull-reflected", "shimmering",
            "glimmering", "sunlight-sparkling", "shadowed-browed", "eyelid-fold-asymmetric", "eyebag-asymmetric",
            "iris-flecked", "iris-striated", "iris-ringed", "iris-spotted", "limbal-ringed",
            "thick-limbal-ringed", "faint-limbal-ringed", "prominent-tear-troughed", "smooth under-eyed", "angular under-eyed",
            "moisture-retentive under-eyed", "oily under-eyed", "matte under-eyed", "veiny under-eyed", "minimal under-eye-veined",
            "fatigue-reddened", "sleep-puffed", "crying-puffed", "allergy-puffed", "color-intensity-varied",
            "deep-iris", "bright-iris", "dark-iris", "complex-patterned iris", "simple-patterned iris",
            "symmetrical-eyeballed", "asymmetrical-eyeballed", "elastic-eyelidded", "firm-eyelidded", "saggy-eyelidded",
            "tight-eyelidded", "visible-tear-ducted", "prominent-tear-ducted", "inner-corner-shaped", "outer-corner-shaped"
        ]
        
        o=randint(0,2)
        if o==2 or not injection_activated:
            eye_char= eye_chars[randint(0,len(eye_chars)-1)]
        else:
            if o==1:
                eye_char=dad["Appearance"]["Eye Characteristic"]
            else:
                eye_char=mom["Appearance"]["Eye Characteristic"]
        character_code["Appearance"]["Eye Characteristic"]=eye_char
        
        eyebrow_thicknesses = [
            "very thin", "thin", "medium", "thick", "very thick"
        ]
        o=randint(0,2)
        if o==2 or not injection_activated:
            eyebrow_thickness=eyebrow_thicknesses[randint(0,len(eyebrow_thicknesses)-1)]
        else:
            if o==1:
                eyebrow_thickness=dad["Appearance"]["Eyebrow Thickness"]
            else:
                eyebrow_thickness=mom["Appearance"]["Eyebrow Thickness"]
        
        character_code["Appearance"]["Eyebrow Thickness"]=eyebrow_thickness


        nose_shapes = [
            "aquiline", "roman", "greek", "straight", "convex",
            "concave", "hooked", "hawk", "snub", "upturned",
            "button", "celestial", "turned-up", "flat", "broad",
            "narrow", "long", "short", "pointed", "round",
            "triangular", "fleshy tip", "bulbous tip", "hooked tip", "flattened tip",
            "prominent bridge", "low bridge", "high bridge", "medium bridge", "sharp bridge",
            "soft bridge", "humped bridge", "dorsal hump", "bumpy bridge", "straight bridge",
            "wide nostrils", "narrow nostrils", "round nostrils", "oval nostrils", "asymmetrical nostrils",
            "flared nostrils", "pinched nostrils", "flat nostrils", "protruding nostrils", "recessed nostrils",
            "long septum", "short septum", "crooked septum", "straight septum", "slanted septum",
            "upturned septum", "downturned septum", "wide septum", "narrow septum", "prominent septum",
            "fleshy bridge", "thin bridge", "rounded bridge", "pointed bridge", "flat bridge",
            "hooked bridge", "arched bridge", "concave bridge", "convex bridge", "tapered bridge",
            "broad tip", "narrow tip", "flat tip", "rounded tip", "pointed tip",
            "droopy tip", "lifted tip", "wide alar base", "narrow alar base", "flared alar base",
            "thin alar base", "asymmetrical tip", "straight tip", "upturned tip", "downturned tip",
            "prominent nostril rim", "flat nostril rim", "curved nostril rim", "rounded nostril rim", "sharp nostril rim",
            "thick columella", "thin columella", "long columella", "short columella", "projected columella",
            "recessed columella", "arched dorsum", "straight dorsum", "humped dorsum", "concave dorsum",
            "convex dorsum", "fleshy dorsum", "thin dorsum", "bony dorsum", "soft dorsum",
            "button nose", "snub nose", "pug nose", "turned-up nose", "celestial nose",
            "hawk nose", "grecian nose", "roman nose", "aquiline nose", "nubian nose",
            "ethiopian nose", "flat nose", "broad nose", "narrow nose", "long nose",
            "short nose", "round nose", "triangular nose", "diamond-shaped nose", "oval nose",
            "pointed nose", "flattened nose", "fleshy nose", "hooked nose", "upturned nostrils",
            "downturned nostrils", "protruding nose", "recessed nose", "asymmetrical nose", "crooked nose",
            "straight nose", "curved nose", "humped nose", "concave nose", "convex nose",
            "tapered nose", "wide nose", "narrow nose", "sharp nose", "soft nose",
            "rounded nose tip", "angular nose tip", "fleshy nose tip", "thin nose tip", "broad nose tip",
            "high bridge", "medium bridge", "low bridge", "narrow bridge", "wide bridge",
            "prominent nose", "subtle nose", "delicate nose", "strong nose", "small nose",
            "large nose", "button tip", "snub tip", "pointed tip", "rounded tip",
            "hooked tip", "upturned tip", "droopy tip", "flat tip", "fleshy tip",
            "thin tip", "thick tip", "projected tip", "recessed tip", "arched tip",
            "straight tip", "concave tip", "convex tip", "tapered tip", "broad tip",
            "long nostrils", "short nostrils", "round nostrils", "oval nostrils", "flat nostrils",
            "wide nostrils", "narrow nostrils", "flared nostrils", "pinched nostrils", "protruding nostrils",
            "recessed nostrils", "fleshy bridge", "thin bridge", "bony bridge", "soft bridge", "curved bridge",
            "humped bridge", "concave bridge", "convex bridge", "straight bridge", "arched bridge"
        ]
        
        if injection_activated:
            o=randint(0,1)
            if o==1:
                nose_shape=dad["Appearance"]["Nose Shape"]
            else:
                nose_shape=mom["Appearance"]["Nose Shape"]
        else:
            nose_shape= nose_shapes[randint(0,len(nose_shapes)-1)]
        character_code["Appearance"]["Nose Shape"]=nose_shape
        

        # Hair
        hair_lengths_male = [
            "buzz cut", "ear-length", "chin-length", "shoulder-length", "collarbone-length",
            "crew cut", "buzzed top long sides", "high-top fade", "mohawk short", "mohawk long"
        ]
        hair_lengths_female = [
            "chin-length", "shoulder-length", "collarbone-length",
            "mid-back length", "waist-length", "hip-length", "tailbone-length", "knee-length",
            "ankle-length", "floor-length", "pixie cut", "bob cut", "lob (long bob)",
            "shag cut", "layered shoulder-length", "layered mid-back", "layered waist-length", "asymmetrical bob",
            "angled bob"
        ]
        
        hairstyles_low_male = [
        "short natural cut", "short cropped back", "short sides long top", "messy top crop", "slightly wavy top",
        "straight top", "side-parted short", "center-parted short", "uneven bangs", "chin-length fringe",
        "short curly top", "tight curls top", "loose curls top", "short wavy sides", "slightly shaved sides",
        "medium natural cut", "medium length top", "medium length sides", "medium length back", "medium tousled",
        "shoulder-length natural", "shoulder-length wavy", "shoulder-length straight", "low ponytail", "simple tied ponytail",
        "half tied back", "half up half down", "braided back small", "braided back long", "messy tied back",
        "short unkempt", "medium unkempt", "long unkempt", "topknot small", "topknot medium",
        "topknot loose", "side swept", "center swept", "simple combed back", "slightly tousled",
        "layered top short", "layered sides", "layered back", "low bun", "low knot",
        "high bun simple", "high knot", "side bun", "short crop with side curl", "short crop with back curl",
        "curly fringe", "wavy fringe", "straight fringe", "uneven fringe", "angled fringe",
        "short comb-over", "medium comb-over", "long comb-over", "slightly parted comb-over", "deep parted comb-over",
        "messy comb-over", "natural waves", "loose waves", "tight waves", "wavy top long", "wavy sides short",
        "rough cut", "chopped cut", "jagged cut", "textured top", "textured sides",
        "layered tousle", "natural tousle", "side tousle", "back tousle", "top tousle",
        "simple bun back", "bun low", "bun mid", "bun slightly off-center", "bun tied with ribbon",
        "ribbon tied ponytail", "ribbon tied bun", "small knot back", "medium knot back", "loose knot back",
        "shaggy short", "shaggy medium", "shaggy long", "curly shaggy", "wavy shaggy",
        "messy layered top", "messy layered sides", "messy layered back", "half tied bun", "half tied knot",
        "braid small top", "braid small back", "braid medium back", "braid long back", "braid slightly off-center",
        "twist small", "twist medium", "twist back", "twist side", "twist top",
        "natural side curl", "natural back curl", "loose side curl", "loose back curl", "short natural curl",
        "medium natural curl", "long natural curl", "small ringlets", "medium ringlets", "long ringlets",
        "partial curl top", "partial curl sides", "partial curl back", "loose ringlets back", "tight ringlets back",
        "natural waves short", "natural waves medium", "natural waves long", "slight waves top", "slight waves sides",
        "slight waves back", "undercut short", "undercut medium", "undercut long", "undercut slightly messy",
        "side braid small", "side braid medium", "side braid long", "back braid small", "back braid medium",
        "back braid long", "simple knot side", "simple knot top", "simple knot back", "low tie knot", "medium tie knot",
        "high tie knot", "half braid top", "half braid back", "half braid side", "small ponytail top", "small ponytail back",
        "small ponytail side", "medium ponytail top", "medium ponytail back", "medium ponytail side", "long ponytail back",
        "long ponytail mid", "long ponytail low", "half bun top", "half bun back", "half bun side",
        "short fringe with waves", "short fringe straight", "short fringe wavy sides", "medium fringe curled", "medium fringe straight",
        "medium fringe wavy", "angled fringe short", "angled fringe medium", "angled fringe long", "uneven fringe wavy",
        "uneven fringe curly", "uneven fringe straight", "side sweep fringe", "center sweep fringe", "messy fringe",
        "top knot tied simple", "top knot tied small", "top knot tied medium", "top knot tied loose", "top knot tied off-center",
        "low ponytail tied simple", "low ponytail tied small", "low ponytail tied medium", "low ponytail tied loose", "low ponytail tied off-center",
        "braided crown short", "braided crown medium", "braided crown long", "braided halo short", "braided halo medium",
        "braided halo long", "twist crown short", "twist crown medium", "twist crown long", "twist halo short",
        "twist halo medium", "twist halo long", "half twist top", "half twist back", "half twist side",
        "simple wave short", "simple wave medium", "simple wave long", "rough wave short", "rough wave medium",
        "rough wave long", "natural curl short", "natural curl medium", "natural curl long", "loose curl top",
        "loose curl sides", "loose curl back", "tight curl top", "tight curl sides", "tight curl back",
        "wavy crop short", "wavy crop medium", "wavy crop long", "textured crop short", "textured crop medium",
        "textured crop long", "messy crop short", "messy crop medium", "messy crop long", "layered crop short",
        "layered crop medium", "layered crop long", "angled crop short", "angled crop medium", "angled crop long",
        "shag crop short", "shag crop medium", "shag crop long", "fringe crop short", "fringe crop medium",
        "fringe crop long", "curly crop short", "curly crop medium", "curly crop long", "tousled crop short",
        "tousled crop medium", "tousled crop long", "half tied crop", "half tied medium", "half tied long",
        "ribbon tied crop", "ribbon tied medium", "ribbon tied long", "side part tied crop", "side part tied medium",
        "side part tied long", "center part tied crop", "center part tied medium", "center part tied long", "low bun crop",
        "low bun medium", "low bun long", "high bun crop", "high bun medium", "high bun long",
        "side bun crop", "side bun medium", "side bun long", "small knot crop", "small knot medium",
        "small knot long", "medium knot crop", "medium knot medium", "medium knot long", "loose knot crop",
        "loose knot medium", "loose knot long"
        ]
        hairstyles_high_male = [
        "full periwig", "long periwig", "shoulder-length periwig", "knee-length periwig", "hip-length periwig",
        "curled periwig", "ringlet periwig", "tight ringlet wig", "loose ringlet wig", "side-swept periwig",
        "center-parted periwig", "high pompadour wig", "low pompadour wig", "powdered pompadour", "natural pompadour",
        "queue wig", "tied queue wig", "low queue wig", "high queue wig", "medium queue wig",
        "full bottom curls", "tight bottom curls", "loose bottom curls", "back rolls wig", "front rolls wig",
        "side rolls wig", "elaborate top knot", "decorated top knot", "ribbon-tied top knot", "bow-tied top knot",
        "wrist-length curls", "shoulder-length curls", "mid-back curls", "knee-length curls", "hip-length curls",
        "powdered curls", "natural curls", "elaborate front curls", "side-swept curls", "curled side locks",
        "short wig with curls", "medium wig with curls", "long wig with curls", "back combed wig", "forward combed wig",
        "decorative lace wig", "lace-framed wig", "small powdered wig", "medium powdered wig", "large powdered wig",
        "high forehead wig", "low forehead wig", "arched forehead wig", "flat forehead wig", "rounded forehead wig",
        "tiered curls", "stacked curls", "layered curls", "looped curls", "spiral curls",
        "side ponytail wig", "low ponytail wig", "high ponytail wig", "medium ponytail wig", "decorative ribbon ponytail",
        "tight ringlet front", "loose ringlet front", "tight ringlet back", "loose ringlet back", "elongated curls side",
        "looped curls side", "vertical curls front", "horizontal curls front", "arched curls back", "rolled curls back",
        "double curls front", "double curls back", "triple curls front", "triple curls back", "quad curls front",
        "quad curls back", "side rolls front", "side rolls back", "front curls with fringe", "side curls with fringe",
        "double rolls front", "double rolls back", "triple rolls front", "triple rolls back", "layered ringlets",
        "tiered ringlets", "decorative curls", "ornamental curls", "powdered back curls",
        "pompadour with curls", "pompadour with rolls", "front pompadour curls", "side pompadour curls", "back pompadour curls",
        "ornamental knot top", "decorative knot top", "bow-tied knot top", "ribboned knot top", "tied knot front",
        "tied knot back", "high side curls", "low side curls", "medium side curls", "elaborate side curls",
        "curled side locks with ribbon", "curled side locks without ribbon", "double side curls", "triple side curls", "quad side curls",
        "full back curls", "tight back curls", "loose back curls", "back rolls", "double back rolls",
        "triple back rolls", "quad back rolls", "elaborate back rolls", "decorated back rolls", "side swept back rolls",
        "pompadour with front rolls", "pompadour with side rolls", "pompadour with back rolls", "high roll front", "high roll back",
        "low roll front", "low roll back", "medium roll front", "medium roll back", "ornamental front roll",
        "ornamental back roll", "powdered front roll", "powdered back roll", "decorative front roll", "decorative back roll",
        "looped pompadour front", "looped pompadour back", "spiral pompadour front", "spiral pompadour back", "tiered pompadour",
        "stacked pompadour", "layered pompadour", "high powdered wig", "medium powdered wig", "low powdered wig",
        "short natural curls", "medium natural curls", "long natural curls", "front tight curls", "front loose curls",
        "side tight curls", "side loose curls", "back tight curls", "back loose curls", "elaborate side locks",
        "ornamental side locks", "ribboned side locks", "decorative side locks", "looped side locks",
        "curled fringe", "tight curled fringe", "loose curled fringe", "front fringe", "side fringe",
        "pompadour with fringe", "high fringe curls", "low fringe curls", "decorative fringe", "ornamental fringe",
        "top knot with ringlets", "top knot with ribbons", "top knot with bow", "side knot with curls", "side knot with ribbon",
        "side knot with bow", "back knot with curls", "back knot with ribbon", "back knot with bow", "medium knot with curls",
        "medium knot with ribbons", "medium knot with bow", "elaborate front knot", "elaborate back knot", "elaborate side knot",
        "small front curls", "medium front curls", "large front curls", "small side curls", "medium side curls",
        "large side curls", "small back curls", "medium back curls", "large back curls", "tiered front curls",
        "tiered side curls", "tiered back curls", "stacked front curls", "stacked side curls", "stacked back curls",
        "ornamental loops front", "ornamental loops side", "ornamental loops back", "decorative loops front", "decorative loops side",
        "decorative loops back", "powdered loops front", "powdered loops side", "powdered loops back", "spiral loops front",
        "spiral loops side", "spiral loops back", "high loop front", "high loop side", "high loop back",
        "low loop front", "low loop side", "low loop back", "medium loop front", "medium loop side",
        "medium loop back", "double loop front", "double loop side", "double loop back", "triple loop front",
        "triple loop side", "triple loop back", "quad loop front", "quad loop side", "quad loop back",
        "tiered knot front", "tiered knot side", "tiered knot back", "stacked knot front", "stacked knot side",
        "stacked knot back", "decorative pompadour front", "decorative pompadour side", "decorative pompadour back", "ornamental pompadour front",
        "ornamental pompadour side", "ornamental pompadour back", "powdered pompadour front", "powdered pompadour side", "powdered pompadour back",
        "high front curls with ribbon", "medium front curls with ribbon", "low front curls with ribbon", "high back curls with ribbon", "medium back curls with ribbon",
        "low back curls with ribbon", "front curls with bow", "side curls with bow", "back curls with bow", "decorative side fringe",
        "ornamental side fringe", "looped side fringe", "curled side fringe", "spiraled side fringe",
        "tiered side fringe", "stacked side fringe", "high side fringe", "medium side fringe", "low side fringe"
        ]
        hairstyles_low_female = [
        "simple bun low", "simple bun mid", "simple bun high", "small bun back", "medium bun back",
        "large bun back", "low ponytail simple", "medium ponytail simple", "high ponytail simple", "loose ponytail back",
        "half up half down", "half tied back", "half loose back", "braided crown small", "braided crown medium",
        "braided crown large", "side braid small", "side braid medium", "side braid long", "back braid small",
        "back braid medium", "back braid long", "loose waves short", "loose waves medium", "loose waves long",
        "natural curls short", "natural curls medium", "natural curls long", "tousled hair short", "tousled hair medium",
        "tousled hair long", "curly fringe", "wavy fringe", "straight fringe", "angled fringe",
        "uneven fringe", "center part loose", "side part loose", "middle part loose", "slightly off center part",
        "messy top small", "messy top medium", "messy top long", "layered top short", "layered top medium",
        "layered top long", "layered sides short", "layered sides medium", "layered sides long", "low bun tied",
        "medium bun tied", "high bun tied", "small knot back", "medium knot back",
        "loose knot back", "half knot top", "half knot back", "half knot side", "small twist back",
        "medium twist back", "loose twist back", "side swept waves", "side swept curls", "side swept straight",
        "low braid back", "medium braid back", "high braid back", "braid looped back", "braid looped side",
        "braid tied with ribbon small", "braid tied with ribbon medium", "braid tied with ribbon large", "ribboned ponytail low", "ribboned ponytail medium",
        "ribboned ponytail high", "simple top knot", "decorative top knot", "half bun with ribbon", "half bun simple",
        "half bun messy", "small ringlets front", "medium ringlets front", "large ringlets front", "small ringlets back", "medium ringlets back",
        "large ringlets back", "front curls short", "front curls medium", "front curls long", "side curls short",
        "side curls medium", "side curls long", "back curls short", "back curls medium", "back curls long",
        "small loose waves", "medium loose waves", "large loose waves", "short tousled waves", "medium tousled waves",
        "long tousled waves", "low pony tied with ribbon", "medium pony tied with ribbon", "high pony tied with ribbon", "half up pony small",
        "half up pony medium", "half up pony long", "braided top small", "braided top medium", "braided top long",
        "top twist short", "top twist medium", "top twist long", "side twist short", "side twist medium", "side twist long",
        "simple loop back", "loop tied back", "half loop back", "half loop top", "half loop side",
        "curly top short", "curly top medium", "curly top long", "wavy top short", "wavy top medium",
        "wavy top long", "straight top short", "straight top medium", "straight top long", "layered back short",
        "layered back medium", "layered back long", "messy braid back", "simple braid back", "half braid back",
        "side braid tied", "side braid looped", "low bun messy", "medium bun messy", "high bun messy",
        "small twist top", "medium twist top", "large twist top", "half twist top", "half twist back",
        "side twist tied", "side twist looped", "front braid short", "front braid medium", "front braid long",
        "low pony messy", "medium pony messy", "high pony messy", "half up bun small", "half up bun medium",
        "half up bun large", "small curls top", "medium curls top", "large curls top", "small curls back",
        "medium curls back", "large curls back", "low knot back", "medium knot back", "high knot back",
        "half knot messy", "half knot tied", "half knot loose", "side knot small", "side knot medium",
        "side knot large", "top knot small", "top knot medium", "top knot loose", "half loop messy",
        "half loop tied", "half loop small", "half loop medium", "half loop large", "braided crown messy",
        "braided crown loose", "braided crown small", "braided crown medium", "braided crown large",
        "low pony tied simple", "medium pony tied simple", "high pony tied simple", "half tied back simple", "half tied back loose",
        "side braid tied simple", "side braid tied loose", "back braid tied simple", "back braid tied loose", "curly fringe front",
        "wavy fringe front", "straight fringe front", "angled fringe front", "uneven fringe front",
        "side swept front waves", "side swept front curls", "side swept front straight", "low bun tied simple", "medium bun tied simple",
        "high bun tied simple", "small twist tied", "medium twist tied", "loose twist tied", "side twist tied simple",
        "side twist tied loose", "half twist tied", "half twist loose", "front curls tied small", "front curls tied medium",
        "front curls tied large", "side curls tied small", "side curls tied medium", "side curls tied large", "back curls tied small",
        "back curls tied medium", "back curls tied large", "loose waves tied small", "loose waves tied medium", "loose waves tied large",
        "short tousled tied", "medium tousled tied", "long tousled tied", "half up pony tied small", "half up pony tied medium",
        "half up pony tied large", "half bun with ribbon small", "half bun with ribbon medium", "half bun with ribbon large", "side braid looped small",
        "side braid looped medium", "side braid looped large", "half up twist small", "half up twist medium", "half up twist large",
        "small ringlets tied", "medium ringlets tied", "large ringlets tied", "back knot tied small", "back knot tied medium",
        "back knot tied large", "top twist tied small", "top twist tied medium", "top twist tied large", "front braid tied small",
        "front braid tied medium", "front braid tied large", "half loop tied small", "half loop tied medium", "half loop tied large",
        "low pony tied loose", "medium pony tied loose", "high pony tied loose", "half up pony tied loose", "half up bun tied loose",
        "side twist tied loose", "top knot tied loose", "half twist tied loose", "side braid tied loose", "back braid tied loose",
        "small curls tied", "medium curls tied", "large curls tied", "half knot tied simple", "half knot tied loose",
        "side knot tied simple", "side knot tied loose", "braided crown tied small", "braided crown tied medium", "braided crown tied large",
        "simple bun tied low", "simple bun tied medium", "simple bun tied high", "loose bun tied low", "loose bun tied medium",
        "loose bun tied high", "half up tied low", "half up tied medium", "half up tied high", "half up tied messy",
        "half up tied loose", "half up tied simple", "braid tied low", "braid tied medium", "braid tied high"
        ]
        hairstyles_high_female = [
        "tall pouf front", "tall pouf back", "tall pouf side", "pompadour pouf front", "pompadour pouf back",
        "pompadour pouf side", "elaborate curls front", "elaborate curls back", "elaborate curls side", "tight ringlets front",
        "tight ringlets back", "tight ringlets side", "loose ringlets front", "loose ringlets back", "loose ringlets side",
        "high top curls", "medium top curls", "low top curls", "spiral top curls", "tiered top curls",
        "stacked top curls", "ornamental top curls", "decorative top curls", "powdered top curls", "ribboned top curls",
        "side pouf curls", "side pouf rolls", "side pouf waves", "side fringe pouf", "side twist pouf",
        "back pouf curls", "back pouf rolls", "back pouf waves", "back high knot", "back medium knot",
        "back low knot", "top knot elaborate", "top knot decorative", "top knot with ribbons", "top knot with bows",
        "pompadour curls", "pompadour rolls", "pompadour fringe", "pompadour back knot", "pompadour side knot",
        "tiered pouf", "layered pouf", "stacked pouf", "looped pouf", "spiraled pouf",
        "braided crown small", "braided crown medium", "braided crown large", "braided halo small", "braided halo medium",
        "braided halo large", "front curls with fringe", "side curls with fringe", "back curls with fringe", "high spiral curls front",
        "medium spiral curls front", "low spiral curls front", "spiral curls back", "spiral curls side", "tight spiral top",
        "loose spiral top", "tiered ringlets", "stacked ringlets", "looped ringlets", "decorative ringlets",
        "ornamental ringlets", "powdered ringlets", "ribboned ringlets", "bow-tied ringlets", "front pouf small",
        "front pouf medium", "front pouf large", "side pouf small", "side pouf medium", "side pouf large",
        "back pouf small", "back pouf medium", "back pouf large", "front twist small", "front twist medium",
        "front twist large", "side twist small", "side twist medium", "side twist large", "back twist small",
        "back twist medium", "back twist large", "top fringe curls", "side fringe curls", "back fringe curls",
        "front braided loop", "side braided loop", "back braided loop", "tiered loops front", "tiered loops side",
        "tiered loops back", "stacked loops front", "stacked loops side", "stacked loops back", "ornamental loops front",
        "ornamental loops side", "ornamental loops back", "decorative loops front", "decorative loops side", "decorative loops back",
        "powdered loops front", "powdered loops side", "powdered loops back", "spiral loops front", "spiral loops side",
        "spiral loops back", "high loop front", "high loop side", "high loop back", "medium loop front",
        "medium loop side", "medium loop back", "low loop front", "low loop side", "low loop back",
        "double loop front", "double loop side", "double loop back", "triple loop front", "triple loop side",
        "triple loop back", "quad loop front", "quad loop side", "quad loop back", "decorative bun front",
        "decorative bun side", "decorative bun back", "ornamental bun front", "ornamental bun side", "ornamental bun back",
        "powdered bun front", "powdered bun side", "powdered bun back", "high bun front", "high bun side",
        "high bun back", "medium bun front", "medium bun side", "medium bun back", "low bun front",
        "low bun side", "low bun back", "side looped bun", "back looped bun", "top looped bun",
        "half up pouf front", "half up pouf side", "half up pouf back", "half up braids front", "half up braids side",
        "half up braids back", "half up twists front", "half up twists side", "half up twists back", "top twist front",
        "top twist side", "top twist back", "side twist front", "side twist back", "back twist front",
        "back twist side", "high side curls front", "high side curls back", "high side curls side", "medium side curls front",
        "medium side curls back", "medium side curls side", "low side curls front", "low side curls back", "low side curls side",
        "decorative fringe front", "ornamental fringe front", "curled fringe front", "curled fringe side", "curled fringe back",
        "powdered fringe front", "powdered fringe side", "powdered fringe back", "tiered fringe front", "tiered fringe side",
        "tiered fringe back", "stacked fringe front", "stacked fringe side", "stacked fringe back", "ribboned fringe front",
        "ribboned fringe side", "ribboned fringe back", "bow-tied fringe front", "bow-tied fringe side", "bow-tied fringe back",
        "spiraled top knot", "looped top knot", "tiered top knot", "stacked top knot", "ornamental top knot",
        "decorative top knot", "powdered top knot", "braided top knot", "ribboned top knot", "bow-tied top knot",
        "decorative curls front", "decorative curls back", "decorative curls side", "ornamental curls front", "ornamental curls back",
        "ornamental curls side", "tiered curls front", "tiered curls back", "tiered curls side", "stacked curls front",
        "stacked curls back", "stacked curls side", "front spiral curls", "side spiral curls", "back spiral curls",
        "tight ringlet front", "tight ringlet side", "tight ringlet back", "loose ringlet front", "loose ringlet side",
        "loose ringlet back", "ornamental ringlet front", "ornamental ringlet side", "ornamental ringlet back", "decorative ringlet front",
        "decorative ringlet side", "decorative ringlet back", "tiered ringlet front", "tiered ringlet side", "tiered ringlet back",
        "stacked ringlet front", "stacked ringlet side", "stacked ringlet back", "high pouf front", "high pouf side",
        "high pouf back", "medium pouf front", "medium pouf side", "medium pouf back", "low pouf front",
        "low pouf side", "low pouf back", "front braided pouf", "side braided pouf", "back braided pouf",
        "decorative pouf front", "decorative pouf side", "decorative pouf back", "ornamental pouf front", "ornamental pouf side",
        "ornamental pouf back", "powdered pouf front", "powdered pouf side", "powdered pouf back", "ribboned pouf front",
        "ribboned pouf side", "ribboned pouf back", "bow-tied pouf front", "bow-tied pouf side", "bow-tied pouf back",
        "spiral pouf front", "spiral pouf side", "spiral pouf back", "layered pouf front", "layered pouf side",
        "layered pouf back", "stacked pouf front", "stacked pouf side", "stacked pouf back", "top spiral pouf",
        "top looped pouf", "half up spiral pouf", "half up looped pouf", "half up braided pouf", "half up tiered pouf",
        "half up stacked pouf", "decorative half up pouf", "ornamental half up pouf", "powdered half up pouf", "ribboned half up pouf",
        "bow-tied half up pouf", "tiered front curls", "tiered side curls", "tiered back curls", "stacked front curls",
        "stacked side curls", "stacked back curls", "spiraled front curls", "spiraled side curls", "spiraled back curls",
        "ornamental front curls", "ornamental side curls", "ornamental back curls", "decorative front curls", "decorative side curls",
        "decorative back curls"
        ]

        hair_quirks = [
        "with a cowlick", "with a widow's peak", "with a double cowlick", "with a natural parting", "with an uneven hairline",
        "with a receding hairline", "with a low hairline", "with a high hairline", "with an m-shaped hairline", "with a v-shaped hairline",
        "with a zigzag part", "with a center part", "with a side part on the left", "with a side part on the right", "with a deep side part on the left",
        "with a deep side part on the right", "with curly ends", "with frizzy ends", "with split ends", "with dry ends",
        "with oily roots", "with dry roots", "with a mixed scalp", "with a thinning crown", "with thinning temples",
        "with a dense crown", "with dense sides", "with uneven density", "with patchy growth", "with fast growth",
        "with slow growth", "with double strands", "with triple strands", "with flyaways", "with baby hairs",
        "with short hairs around the nape", "with wispy edges", "with tapered ends", "with blunt ends", "with rounded ends",
        "with layered ends", "with irregular layers", "with uneven layers", "with asymmetrical layers", "with curl pattern variation",
        "with loose curls", "with tight curls", "with ringlets", "with spirals", "with waves",
        "with loose waves", "with tight waves", "with natural waves", "with coarse texture", "with fine texture",
        "with silky texture", "with wiry texture", "with soft texture", "with rough texture", "with thick strands",
        "with thin strands", "with dense strands", "with sparse strands", "with fragile strands",
        "with elastic strands", "with brittle strands", "with static hair", "with shiny hair", "with matte hair",
        "with dull hair", "with reflective hair", "with glossy hair", "with dry hair", "with oily hair",
        "with porous hair", "with non-porous hair", "with frizz-prone hair", "with smooth-prone hair", "with kink-prone hair",
        "with curl retention", "with wave retention", "with coil retention", "with volume at the crown", "with volume at the roots",
        "with volume at the ends", "with flat crown", "with flat roots", "with flat ends",
        "with springy ends", "with springy mid-length", "with springy roots", "with weightless hair", "with heavy hair",
        "with hair that bends easily", "with hair that resists bending", "with hair that twists naturally", "with tangle-prone hair", "with knot-prone hair",
        "with hair shedding", "with hair breakage", "with hair split tendency", "with resilient hair", "with elastic hair",
        "with hair fray", "with natural highlights", "with natural lowlights", "with sun-bleached tips", "with dark roots",
        "with light roots", "with uneven color", "with streaked color", "with pigmented tips", "with faded tips",
        "with a halo effect", "with a crown spiral", "with a front cowlick", "with a temple cowlick", "with a nape cowlick",
        "with hair sticking out at the sides", "with hair curling at the nape", "with hair curling at the ends", "with hair curling inward", "with hair curling outward",
        "with hair that flips naturally", "with hair that falls forward", "with hair that falls backward", "with hair that falls sideways", "with hair that clumps together",
        "with hair that separates easily", "with hair that twists into spirals", "with hair that coils on itself", "with hair that forms waves", "with hair that forms kinks",
        "with hair prone to frizz in humidity", "with hair that becomes limp in humidity", "with hair that retains volume in humidity", "with hair that tangles in wind", "with hair that straightens in wind",
        "with hair prone to static", "with hair prone to flyaways", "with hair that bends under weight", "with hair that lifts naturally", "with hair that flips at the ends",
        "with hair that parts unevenly", "with hair that refuses to part", "with hair that sticks to the forehead", "with hair that sticks to the neck", "with hair that clings to the shoulders",
        "with hair that mats easily", "with hair that separates into strands", "with hair that forms a natural bun", "with hair that forms a natural ponytail", "with hair that bunches at the nape",
        "with hair that bends unevenly", "with hair spiraling at the temple", "with hair waving at the crown", "with hair kinking at the ends", "with hair coiling at the roots",
        "with hair that resists heat", "with hair that responds to heat", "with hair that holds shape when styled", "with hair that returns to its natural shape", "with hair that resists products",
        "with hair that absorbs products", "with hair that smooths easily", "with hair that resists smoothing", "with hair that sticks to a comb", "with hair that slips through a comb",
        "with hair tangling around a brush", "with hair slipping through a brush", "with hair that twists naturally into a braid", "with hair that refuses braids", "with hair that sticks in braids",
        "with a halo of curls", "with a natural fringe", "with a fringe that refuses to form", "with hair that flares naturally", "with hair that flattens naturally",
        "with hair that clumps in rain", "with hair that frizzes in rain", "with hair that sticks when wet", "with hair that clings when wet", "with hair that separates when wet",
        "with hair that dries stiff", "with hair that dries soft", "with hair that dries straight", "with hair that dries wavy", "with hair that dries curly",
        "with hair that retains its shape after washing", "with hair that reverts after washing", "with hair forming natural volume after washing", "with hair flattening after washing", "with hair tangling after washing"
        ]
        if gender==m:
            h_len = hair_lengths_male[randint(0, 9)]
            o=randint(0,2)
            if o>0 or not injection_activated:
                if status=="Slave" or status=="Unidentified" or status=="Foreign Visitor" or status=="Free Laborer":
                    hairstyle=hairstyles_low_male[randint(0,len(hairstyles_low_male)-1)]
                else:
                    hairstyle = hairstyles_high_male[randint(0, len(hairstyles_high_male)-1)]
            else:
                hairstyle=dad["Appearance"]["Hairstyle"]
        else:
            h_len = hair_lengths_female[randint(0, 18)]
            o=randint(0,2)
            if o>0 or not injection_activated:
                if status=="Slave" or status=="Unidentified" or status=="Foreign Visitor" or status=="Free Laborer":
                    hairstyle=hairstyles_low_female[randint(0,len(hairstyles_low_female)-1)]
                else:
                    hairstyle = hairstyles_high_female[randint(0, len(hairstyles_high_female)-1)]
            else:
                hairstyle=mom["Appearance"]["Hairstyle"]
        
        
        character_code["Appearance"]["Hairstyle"]=hairstyle

        if injection_activated:
            o=randint(0,1)
            if o==1:
                h_tex=dad["Appearance"]["Hair Texture"]
            else:
                h_tex=mom["Appearance"]["Hair Texture"]
        else:
            h_tex=source_genes["hair shape"][randint(0,len(source_genes["hair shape"])-1)]
        
        
        h_qui=hair_quirks[randint(0,len(hair_quirks)-1)]
        
        character_code["Appearance"]["Hair Texture"]=h_tex
        character_code["Appearance"]["Hair Quirk"]=h_qui

        # Body
        
        fat_lvl_L = [
            "scrawny", "very thin", "slender", "fair", "chubby", "athletic", "buff","lean","fit"
        ]
        fat_lvl_H = [
            "scrawny", "very thin", "slender", "fair", "chubby", "athletic", "buff", "lean", "fit",
            "fat", "obese"
        ]
        body_heights = [
            "very short", "short", "slightly short", "average", "slightly tall",
            "tall", "very tall", "extremely tall"
        ]
        breast_shapes = [
            "round", "full", "teardrop", "asymmetrical", "wide set",
            "close set", "shallow", "projecting", "narrow", "sagging"
        ]
        breast_sizes = [
            "very small", "small", "slightly small", "medium", "slightly large",
            "large", "very large", "extra large"
        ]
        fem_waists = [
            "snatched", "straight", "wrapped"
        ]
        fem_hips= [
            "narrow", "medium", "wide", "round", "slightly sloped"
        ]
        muscle_defs = [
            "no", "very low", "low", "moderate", "slightly defined",
            "defined", "very defined", "extremely defined"
        ]
        fat_distros = [
            "around the abdomen", "on the thighs", "on the hips", "on the buttocks", "around the waist",
            "on the upper arms", "on the lower arms", "on the chest", "on the back", "on the neck",
            "around the shoulders", "on the calves", "on the ankles", "on the knees", "on the face",
            "under the chin", "around the jawline", "on the forearms", "on the hands", "on the lower back",
            "around the ribs", "around the belly button", "around the navel", "on the thighs and buttocks", "on the hips and waist",
            "on the abdomen and chest", "on the upper arms and shoulders", "on the lower back and buttocks", "on the thighs and calves", "on the face and neck",
            "around the eyes and cheeks", "on the chin and jawline", "on the upper back and shoulders", "around the knees and calves", "on the forearms and hands",
            "on the stomach and sides", "around the waist and lower back", "on the hips and thighs", "on the chest and upper arms", "on the neck and shoulders",
            "on the inner thighs", "on the outer thighs", "on the lower abdomen", "around the waist and abdomen", "on the buttocks and hips",
            "on the upper chest", "on the lower chest", "around the ribcage", "on the upper back", "on the lower arms and wrists"
        ] #50

        standing_postures= [
            "arms crossed", "arms behind back", "arms on hips", "hands in pockets", "hands clasped in front",
            "hands clasped behind back", "hands on thighs", "hands on chest", "hands on head", "hands folded",
            "hands hanging loosely", "hands fiddling with object", "hands adjusting clothes", "hands in belt loops",
            "arms hanging loosely", "arms stretched overhead", "arms swinging slightly", "arms resting on table",
            "arms resting on chair back", "one hand on hip", "one hand behind head", "one hand in pocket",
            "one hand holding object", "one hand scratching head", "one leg crossed over other", "legs apart",
            "legs together", "weight on left leg", "weight on right leg", "weight evenly distributed",
            "knees slightly bent", "knees locked", "ankles crossed", "toes pointed outward", "toes pointed inward",
            "back straight", "back slightly bent", "back slouched", "shoulders squared", "shoulders relaxed",
            "shoulders hunched", "neck tilted left", "neck tilted right", "neck forward", "neck back",
            "chin up", "chin down", "head tilted", "head nodding slightly", "head shaking slightly", "gaze up",
            "gaze down", "gaze straight ahead", "gaze left", "gaze right", "smiling posture", "frowning posture",
            "neutral expression", "thinking posture", "listening posture", "leaning on wall", "leaning on table",
            "leaning on chair", "leaning forward", "leaning backward", "rocking slightly", "shifting weight",
            "bouncing lightly", "tapping foot", "snapping fingers", "adjusting glasses", "biting lip",
            "chewing gum", "scratching nose", "scratching head", "scratching ear", "scratching back of neck",
            "rubbing hands", "rubbing arms", "rubbing eyes", "stretching arms", "stretching back", "stretching legs",
            "scratching leg", "shuffling feet", "swaying side to side", "twisting torso", "twirling hair",
            "holding chin", "holding elbow", "holding wrist", "folding arms loosely", "folding arms tightly",
            "tucking shirt", "rolling sleeves", "clenching fists", "waving hand slightly", "pointing",
            "holding object in front", "holding object at side", "humming posture", "listening with hand on ear",
            "bracing against wall", "resting on one leg", "crossed arms behind head", "arms akimbo", "hands on knees"
        ] #107
        chair_postures = [
            "back straight", "back slouched", "back leaning forward", "back leaning backward", "back resting against chair",
            "shoulders squared", "shoulders relaxed", "shoulders hunched", "arms crossed", "arms on armrests",
            "arms folded on table", "arms on lap", "hands clasped in lap", "hands clasped behind head", "hands behind back",
            "hands on cheeks", "hands supporting chin", "hands fiddling with object", "hands adjusting clothes",
            "hands in pockets", "one arm on armrest", "one arm on table", "legs crossed at knee", "legs crossed at ankle",
            "legs together", "legs apart", "feet flat on floor", "heels raised", "toes raised", "legs tucked under chair",
            "legs extended forward", "one leg over other", "weight on left hip", "weight on right hip",
            "leaning to left side", "leaning to right side", "rocking slightly", "bouncing foot", "tapping foot",
            "ankles crossed", "knees together", "knees apart", "torso twisted left", "torso twisted right",
            "torso leaning forward", "torso leaning back", "head tilted left", "head tilted right", "head forward",
            "head back", "chin resting on hand", "chin up", "chin down", "gaze straight", "gaze down", "gaze up",
            "gaze left", "gaze right", "smiling posture", "frowning posture", "neutral expression", "thinking posture",
            "listening posture", "resting elbow on table", "resting elbow on chair", "holding cup", "holding book",
            "holding phone", "hands clasped behind neck", "arms akimbo", "stretching arms forward", "stretching arms up",
            "stretching back", "stretching legs", "scratching head", "scratching neck", "scratching leg",
            "scratching arm", "rubbing hands", "rubbing eyes", "twisting torso slightly", "tapping fingers",
            "clasping hands tightly", "folding arms loosely", "folding arms tightly", "resting head on arm", "leaning on hand",
            "leaning on elbow", "one leg tucked under", "sitting on edge of chair", "sitting cross-legged",
            "sitting lotus-style", "knees bent to side", "legs dangling", "feet tucked under chair", "legs swinging",
            "leaning side-to-side", "twirling hair", "holding head", "holding wrist", "hugging knees",
            "arms around back of chair", "hands on knees", "hands on thighs", "stretching neck", "adjusting glasses",
            "leaning forward on table", "leaning backward on chair", "slouching with hands behind head", "folding legs under body"
        ]
        floor_postures = [
            "cross-legged", "legs straight forward", "legs bent to one side", "legs bent in front", "kneeling upright",
            "kneeling with torso forward", "kneeling with torso back", "half-kneeling left leg forward", "half-kneeling right leg forward",
            "legs tucked under", "legs crossed at ankle", "legs extended to side", "legs in lotus position", "legs in half-lotus",
            "legs in Burmese style", "legs in seiza", "one leg bent, one leg straight", "one leg crossed over other", "legs folded in front",
            "legs stretched to one side", "legs stretched diagonally", "legs tucked sideways", "legs in diamond shape",
            "torso upright", "torso slouched", "torso leaning forward", "torso leaning back", "torso leaning left", "torso leaning right",
            "torso twisted left", "torso twisted right", "hands on knees", "hands on ankles", "hands on floor behind", "hands on floor front",
            "hands clasped in lap", "hands folded in lap", "hands resting on thighs", "hands supporting chin", "hands holding object",
            "arms crossed", "arms behind back", "arms on knees", "arms resting on floor", "arms stretched forward", "arms stretched upward",
            "arms stretched sideways", "head upright", "head tilted left", "head tilted right", "head forward", "head back",
            "chin resting on hand", "chin up", "chin down", "gaze straight", "gaze down", "gaze up", "gaze left", "gaze right",
            "back straight", "back rounded", "back slightly arched", "back leaning on wall", "back leaning on another person/object",
            "shoulders squared", "shoulders relaxed", "shoulders hunched", "shoulders leaning forward", "shoulders leaning back",
            "knees together", "knees apart", "ankles crossed", "feet flat", "heels raised", "toes tucked", "toes pointed",
            "rocking slightly", "shifting weight", "bouncing lightly", "stretching arms", "stretching back", "stretching legs",
            "scratching head", "scratching neck", "scratching arm", "scratching leg", "rubbing hands", "rubbing arms", "rubbing eyes",
            "twisting torso", "twirling hair", "holding chin", "holding elbow", "holding wrist", "folding arms loosely",
            "folding arms tightly", "hugging knees", "sitting on heels", "sitting on side", "leaning on elbow", "resting head on hand"
        ]
        limb_proportions = [
            "long arms, short legs, normal torso",
            "short arms, long legs, normal torso",
            "normal arms, normal legs, normal torso",
            "long arms, long legs, long torso",
            "short arms, short legs, short torso",
            "long arms, normal legs, short torso",
            "short arms, normal legs, long torso",
            "normal arms, long legs, short torso",
            "normal arms, short legs, long torso",
            "long arms, short legs, long torso",
            "short arms, long legs, short torso",
            "very long arms, normal legs, normal torso",
            "normal arms, very long legs, normal torso",
            "normal arms, normal legs, very long torso",
            "very short arms, normal legs, normal torso",
            "normal arms, very short legs, normal torso",
            "normal arms, normal legs, very short torso",
            "long arms, long legs, short torso",
            "short arms, short legs, long torso",
            "long arms, normal legs, normal torso",
            "short arms, normal legs, normal torso",
            "normal arms, long legs, normal torso",
            "normal arms, short legs, normal torso",
            "long arms, short legs, short torso",
            "short arms, long legs, long torso",
            "long arms, long legs, normal torso",
            "short arms, short legs, normal torso",
            "very long arms, long legs, normal torso",
            "long arms, very long legs, normal torso",
            "normal arms, long legs, long torso",
            "long arms, normal legs, long torso",
            "short arms, normal legs, short torso",
            "normal arms, short legs, short torso",
            "normal arms, very short legs, long torso",
            "very short arms, normal legs, long torso",
            "very long arms, short legs, normal torso",
            "short arms, very long legs, normal torso",
            "long arms, short legs, very long torso",
            "short arms, long legs, very short torso",
            "normal arms, very long legs, very long torso",
            "very long arms, normal legs, very short torso",
            "very short arms, normal legs, very long torso",
            "normal arms, normal legs, slightly long torso",
            "slightly long arms, normal legs, normal torso",
            "normal arms, slightly short legs, normal torso",
            "slightly short arms, normal legs, normal torso",
            "slightly long arms, slightly long legs, normal torso",
            "slightly short arms, slightly short legs, normal torso",
            "long arms, slightly short legs, normal torso",
            "short arms, slightly long legs, normal torso",
            "normal arms, long legs, slightly short torso"
        ]
        body_quirks = [
        "freckles on arms", "freckles on shoulders", "freckles on back", "freckles on hands", "freckles on legs",
        "a birthmark on arm", "a birthmark on leg", "a birthmark on shoulder", "a birthmark on back", "a birthmark on chest",
        "a small scar on arm", "a small scar on leg", "a small scar on back", "a small scar on hand", "a small scar on foot",
        "a long scar on arm", "a long scar on leg", "a long scar on back", "a long scar on hand", "a long scar on foot",
        "a tattoo on arm", "a tattoo on leg", "a tattoo on back", "a tattoo on shoulder", "a tattoo on chest",
        "freckles on torso", "a birthmark on torso", "a scar on torso", "a tattoo on torso", "a mole on arm",
        "a mole on leg", "a mole on back", "a mole on chest", "a mole on hand", "a mole on foot", "veins visible on hands",
        "veins visible on arms", "veins visible on legs", "veins visible on feet", "veins visible on chest",
        "thin skin showing veins", "knobby elbows", "knobby knees", "hairy arms", "hairy legs",
        "hairy chest", "hairy back", "hairy feet", "hairy hands", "slightly webbed fingers",
        "slightly webbed toes", "long fingernails", "long toenails", "short fingernails", "short toenails",
        "calloused hands", "calloused feet", "rough elbows", "rough knees", "soft hands",
        "soft feet", "uneven skin tone", "patchy skin", "frequent goosebumps", "stretch marks on arms",
        "stretch marks on legs", "stretch marks on torso", "stretch marks on hips", "stretch marks on back",
        "dimples on elbows", "dimples on knees", "veiny hands", "veiny feet", "bony wrists",
        "bony ankles", "thick wrists", "thick ankles", "knuckle bumps", "joint creases", "extra finger creases",
        "extra toe creases", "slightly bowed arms", "slightly bowed legs", "faint scars on torso", "faint scars on arms",
        "faint scars on legs", "faint scars on back", "faint scars on chest", "tanned hands", "tanned feet",
        "pale hands", "pale feet", "hairless arms", "hairless legs", "hairless chest", "hairless back",
        "calloused heels", "blistered toes", "bunions", "hammer toes", "long toes", "short toes", "long fingers",
        "short fingers", "crooked fingers", "crooked toes", "veiny forearms", "veiny calves", "swollen knuckles",
        "swollen ankles", "swollen fingers", "swollen toes", "hairy knuckles", "hairy forearms", "hairy calves",
        "hairy thighs", "scars on feet", "scars on hands", "scars on elbows", "scars on knees", "freckles on feet",
        "freckles on hands", "birthmarks on feet", "birthmarks on hands", "vein patterns on arms", "vein patterns on legs",
        "slightly crooked wrists", "slightly crooked elbows", "slightly crooked knees", "thick knuckles", "thin knuckles",
        "hairless knuckles", "hairless forearms", "hairless calves", "hairless thighs", "calloused palms",
        "rough palms", "rough soles", "smooth soles", "rough heels", "soft heels", "scarred palms", "scarred soles",
        "faint veins on chest", "faint veins on back", "veiny shoulders", "prominent shoulder blades", "prominent collarbones",
        "sunspots on arms", "sunspots on legs", "sunspots on back", "sunspots on chest", "moles on feet",
        "moles on hands", "moles on arms", "moles on legs", "extra knuckle folds", "extra toe folds",
        "curved fingers", "curved toes", "thick toenails", "thin toenails", "calloused fingers", "soft fingers",
        "rough fingertips", "smooth fingertips", "hair on fingers", "hair on toes", "small scars on fingers",
        "small scars on toes", "small scars on wrists", "small scars on ankles", "slightly bent fingers", "slightly bent toes",
        "big veins on back of hands", "big veins on tops of feet", "freckles on shoulders", "freckles on hips", "freckles on torso",
        "a birthmark on torso", "a birthmark on hips", "small burns on arms", "small burns on legs", "small burns on hands",
        "small burns on feet", "mole clusters on arms", "mole clusters on legs", "mole clusters on back", "mole clusters on chest",
        "hair whorls on arms", "hair whorls on legs", "hair whorls on back", "hair whorls on chest", "patchy hair on arms",
        "patchy hair on legs", "patchy hair on chest", "patchy hair on back", "stubble on arms", "stubble on legs",
        "stubble on chest", "stubble on back", "tiny scars on toes", "tiny scars on fingers", "tiny scars on knees",
        "tiny scars on elbows", "calluses on fingertips", "blisters on fingers", "blisters on toes", "blisters on palms",
        "blisters on soles", "fingernail ridges", "toenail ridges", "curved fingernails", "curved toenails", "cuticle issues",
        "slight swelling in feet", "slight swelling in hands", "knobby toes", "knobby fingers", "rough heels", "soft heels",
        "prominent veins on torso", "prominent veins on shoulders", "hairy elbows", "hairy knees", "hairy toes", "hairy fingers",
        "dry hands", "dry feet", "dry elbows", "dry knees", "soft elbows", "soft knees", "soft wrists", "soft ankles",
        "rough wrists", "rough ankles", "patchy skin on feet", "patchy skin on hands", "patchy skin on arms", "patchy skin on legs",
        "patchy skin on torso", "patchy skin on back", "calloused knuckles", "soft knuckles", "veiny knuckles", "hairless knuckles",
        "slightly bent wrists", "slightly bent ankles", "a small wart on hand", "a small wart on foot", "a small wart on elbow",
        "a small wart on knee", "scarred elbows", "scarred knees", "scarred wrists", "scarred ankles", "uneven skin tone on hands",
        "uneven skin tone on feet", "uneven skin tone on arms", "uneven skin tone on legs", "uneven skin tone on torso",
        "uneven skin tone on back", "slightly peeling skin", "slightly flaky skin", "slightly rough skin", "slightly soft skin",
        "slightly shiny skin", "slightly dull skin", "freckles in clusters", "moles in clusters", "scars in clusters",
        "veins in clusters", "hair in clusters", "skin folds on wrists", "skin folds on ankles", "skin folds on elbows",
        "skin folds on knees", "tiny hairs on fingers", "tiny hairs on toes", "tiny hairs on arms", "tiny hairs on legs",
        "tiny hairs on torso", "tiny hairs on back", "rough patches on elbows", "rough patches on knees", "rough patches on hands",
        "rough patches on feet", "calloused palms", "calloused soles", "hairy back of hands", "hairy top of feet", "small bumps on arms",
        "small bumps on legs", "small bumps on torso", "small bumps on back", "small bumps on hands", "small bumps on feet",
        "slightly peeling cuticles", "slightly dry cuticles", "slightly oily skin on hands", "slightly oily skin on feet",
        "veiny tops of feet", "veiny backs of hands", "slightly tanned skin on arms", "slightly tanned skin on legs",
        "slightly tanned skin on torso", "slightly tanned skin on back", "faint stretch marks on arms", "faint stretch marks on legs",
        "faint stretch marks on torso", "faint stretch marks on hips", "faint stretch marks on back", "light scars on feet",
        "light scars on hands", "light scars on arms", "light scars on legs", "light scars on torso", "light scars on back",
        "hairless toes", "hairless fingers", "hairless arms", "hairless legs", "hairless torso", "hairless back"
        ] 
        
        
        if gender==m:
            o=randint(0,2)
            if o>0 or not injection_activated:
                body_shape = source_genes["male body shape"][randint(0,len(source_genes["male body shape"])-1)]
            else:
                body_shape= dad["Appearance"]["Body Shape"]
        else:
            o=randint(0,2)
            if o>0 or not injection_activated:
                body_shape=source_genes["female body shape"][randint(0,len(source_genes["female body shape"])-1)]
            else:
                body_shape= mom["Appearance"]["Body Shape"]

            o=randint(1,3)
            if o==1 or not injection_activated:
                breast_shape=breast_shapes[randint(0,9)]
            else:
                breast_shape=mom["Appearance"]["Breast Shape"]
            character_code["Appearance"]["Breast Shape"]=breast_shape
            o=randint(1,3)
            if o==1 or not injection_activated:
                breast_size=breast_sizes[randint(0,len(breast_sizes)-1)]
            else:
                breast_size=mom["Appearance"]["Breast Size"]
            character_code["Appearance"]["Breast Size"]=breast_size
            o=randint(1,3)
            if o==1 or not injection_activated:
                f_waist=fem_waists[randint(0,2)]
            else:
                f_waist=mom["Appearance"]["Waist"]
            character_code["Appearance"]["Waist"]=f_waist
            o=randint(1,3)
            if o==1 or not injection_activated:
                f_hips = fem_hips[randint(0, len(fem_hips)-1)]
            else:
                f_hips=mom["Appearance"]["Hips"]
            character_code["Appearance"]["Hips"]=f_hips
            
        
        if status=="Slave" or status=="Unidentified" or status=="Foreign Visitor" or status=="Free Laborer":
            if o==2 or not injection_activated:
                fat_lvl=fat_lvl_L[randint(0,4)]
            else:
                if o==1:
                    fat_lvl=dad["Appearance"]["Fat Level"]
                else:
                    fat_lvl=mom["Appearance"]["Fat Level"]
            
            if o==2 or not injection_activated:
                height=body_heights[randint(0,len(body_heights)-1)]
            else:
                if o==1:
                    height=dad["Appearance"]["Height"]
                else:
                    height=mom["Appearance"]["Height"]
        else:
            if o==2 or not injection_activated:
                fat_lvl=fat_lvl_H[randint(0,6)]
            else:
                if o==1:
                    fat_lvl=dad["Appearance"]["Fat Level"]
                else:
                    fat_lvl=mom["Appearance"]["Fat Level"]
            
            if o==2 or not injection_activated:
                height=body_heights[randint(0,len(body_heights)-1)]
            else:
                if o==1:
                    height=dad["Appearance"]["Height"]
                else:
                    height=mom["Appearance"]["Height"]
        
        character_code["Appearance"]["Body Shape"]=body_shape
        character_code["Appearance"]["Height"]=height
        character_code["Appearance"]["Fat Level"]=fat_lvl
        

        muscle_def=muscle_defs[randint(0,7)]
        fat_distro=fat_distros[randint(0,49)]
        standing_posture=standing_postures[randint(0,106)]
        chair_posture=chair_postures[randint(0,109)]
        floor_posture=floor_postures[randint(0,101)]
        o=randint(0,3)
        if o>1 or not injection_activated:
            body_quirk=body_quirks[randint(0,len(body_quirks)-1)]
        else:
            if o==1:
                body_quirk=dad["Appearance"]["Body Quirk"]
            else:
                body_quirk=mom["Appearance"]["Body Quirk"]
        
        hands=sizes[randint(0,2)]
        feet=sizes[randint(0,2)]
        butt=sizes[randint(0,2)]
        character_code["Appearance"]["Body Quirk"]=body_quirk
        character_code["Appearance"]["Hand Size"]=hands
        character_code["Appearance"]["Foot Size"]=feet
        character_code["Appearance"]["Backside Size"]=butt
        character_code["Appearance"]["Muscle Definition"]=muscle_def
        character_code["Appearance"]["Fat Distribution Pattern"]=fat_distro
        character_code["Habits"]["Standing Posture"]=standing_posture
        character_code["Habits"]["Chair Posture"]=chair_posture
        character_code["Habits"]["Ground Posture"]=floor_posture
        


        if injection_activated:
            o=randint(0,1)
            if o==1:
                skin_tone=dad["Appearance"]["Skin Tone"]
            else:
                skin_tone=mom["Appearance"]["Skin Tone"]
        else:
            skin_tone=source_genes["skin tone"][randint(0,len(source_genes["skin tone"])-1)]
        character_code["Appearance"]["Skin Tone"]=skin_tone
        

        if injection_activated:
            o=randint(0,1)
            if o==1:
                hair_color=dad["Appearance"]["Hair Color"]
            else:
                hair_color=mom["Appearance"]["Hair Color"]
        else:
            hair_color=source_genes["hair color"][randint(0,len(source_genes["hair color"])-1)]

        character_code["Appearance"]["Hair Color"]=hair_color
        

        if injection_activated:
            o=randint(0,1)
            if o==1:
                eye_color=dad["Appearance"]["Eye Color"]
            else:
                eye_color=mom["Appearance"]["Eye Color"]
        else:
            eye_color=source_genes["eye color"][randint(0,len(source_genes["eye color"])-1)]
        character_code["Appearance"]["Eye Color"]=eye_color
        

        # Mobility
        illnesses = [
        "smallpox",
        "measles",
        "scarlet fever",
        "diphtheria",
        "influenza",
        "tuberculosis",
        "whooping cough",
        "dysentery",
        "consumption",
        "bloody flux",
        "cholera infantum",
        "epidemic typhus",
        "gaol fever",
        "jail fever",
        "camp fever",
        "typhoid fever",
        "yellow fever",
        "malaria",
        "plague",
        "puerperal fever",
        "scurvy",
        "rickets",
        "pellagra",
        "puerperal exhaustion",
        "phthisis",
        "king’s evil",
        "st Anthony’s fire",
        "erysipelas",
        "cramp colic",
        "appendicitis (cramp colic)",
        "croup",
        "membranous croup",
        "chin cough",
        "whooping cough",
        "trench mouth",
        "scarlet rash",
        "rose cold",
        "rubeola (German measles)",
        "rubella",
        "fevers (remitting fever)",
        "dyspepsia",
        "dropsy",
        "ague (malarial fever)",
        "apoplexy",
        "brain fever",
        "bright’s disease",
        "childbed fever",
        "canine madness (rabies)",
        "in anition (starvation)",
        "lock jaw (tetanus)",
        "milk leg",
        "melancholy (depression)",
        "grippe (influenza)",
        "bloody piles (hemorrhoids)",
        "canker/thrush",
        "phthiriasis (lice infestation)",
        "tabes dorsalis",
        "tabes mesenterica",
        "polio (poliomyelitis)",
        "purple urine disease (porphyria)",
        "purple urine attacks",
        "typhus (malignant fever)",
        "enteritis",
        "imposthume",
        "dropsy (edema)",
        "stroke (apoplexy)",
        "cancer (scirrhus)",
        "worms (worm fever)",
        "teething fever",
        "viper’s dance (St. Vitus’ Dance)",
        "womb fever",
        "winter fever (pneumonia)",
        "pox (French pox/syphilis)",
        "pox (variola smallpox)",
        "liver damage (livergrown)",
        "headmouldshot",
        "griping in the guts",
        "imposthume (abscess)",
        "bright’s disease",
        "evil (scrofula)",
        "tetanus (lockjaw)",
        "trench fever",
        "undulant fever (brucellosis)",
        "chicken pox (varicella)",
        "tetanus",
        "wool sorters' disease (anthrax)",
        "swamp sickness",
        "stomatitis",
        "puking fever (milk sickness)",
        "remitting fever",
        "podagra (gout)",
        "puerperal exhaustion",
        "pox-related tertiary symptoms",
        "cancer tumors (scirrhus)",
        "sunstroke",
        "stranger’s fever",
        "worm fit convulsions",
        "dropsy of limbs",
        "lung inflammation (pleurisy)",
        "tonsil infection (quinsy)",
        "tonsillitis",
        "erysipelas (St Anthony’s Fire)",
        "hay fever (rose cold)",
        "scrofula (king’s evil)",
        "rickets",
        "intestinal disorders (sprue)",
        "teeth infection",
        "teething-related convulsions",
        "dysentery variations",
        "intestinal infections",
        "infant diarrhea",
        "(early) cholera",
        "yellow j ac ket (yellow fever)",
        "malaria variants",
        "syphilis (great pox)",
        "syphilis complications",
        "postpartum infections",
        "infantile fevers",
        "hip joint pain (sciatica)",
        "abscesses",
        "ulcers",
        "gangrene",
        "brain disorders (mania)",
        "mental disorders",
        "insanity",
        "convulsions",
        "paralysis",
        "fevers of unknown origin",
        "summer complaint",
        "heatstroke",
        "heat-induced fevers",
        "clothing-related skin boils",
        "ulcerative throat infections",
        "black vomit illnesses",
        "jaundice fevers",
        "bilious fevers",
        "petechial fevers",
        "malignant fevers",
        "brain fevers",
        "hospital fever",
        "ship fever",
        "putrid fevers",
        "camp diarrhea",
        "skin blisters",
        "ulcerative diseases",
        "mortification (necrosis)",
        "phthisic consumption",
        "lymphatic gland diseases",
        "abdominal tuberculosis",
        "spinal tuberculosis",
        "childbed infection",
        "childbirth infections"
        ] #152
        num=randint(0,100)
        o=randint(0,8)
        if o>1 or not injection_activated:
            j=randint(0,len(illnesses)-1)
            if num<10:
                illness=Geno+" contracted "+illnesses[j]+"."
            else:
                illness=""
        else:
            if o==1:
                illness=dad["Appearance"]["Illness"]
            else:
                illness=mom["Appearance"]["Illness"]
        character_code["Appearance"]["Illness"]=illness
        

        mental_illnesses = [
        "melancholia",
        "mania",
        "hysteria",
        "hypochondria",
        "vapors",
        "spleen disorder",
        "religious melancholy",
        "scrupulosity",
        "moral insanity",
        "lunacy",
        "madness",
        "frenzy",
        "derangement",
        "alienation of mind",
        "possession (spiritual attribution)",
        "lycanthropy",
        "monomania",
        "nymphomania",
        "satyrism",
        "erotomania",
        "nostalgia (homesickness)",
        "suicidal melancholy",
        "melancholia with delusions",
        "melancholia with stupor",
        "melancholia agitata",
        "melancholia attonita",
        "hypomania",
        "melancholy from grief",
        "melancholy from lovesickness",
        "melancholy from financial ruin",
        "melancholy from singlehood",
        "melancholy from bereavement",
        "black bile excess disorder",
        "bilious melancholy",
        "sanguine imbalance disorder",
        "choleric frenzy",
        "melancholia religiosa",
        "melancholia erotica",
        "melancholia moralis",
        "melancholia hypochondriaca",
        "fixed delusions",
        "wandering delusions",
        "raving mania",
        "furor",
        "acute mania",
        "chronic mania",
        "partial insanity",
        "periodic insanity",
        "intermittent insanity",
        "epileptic insanity",
        "puerperal insanity",
        "postpartum melancholy",
        "childbed mania",
        "insanity of puberty",
        "insanity of old age",
        "senile insanity",
        "dotage",
        "imbecility",
        "idiocy",
        "cretinism",
        "mental deficiency",
        "congenital idiocy",
        "congenital imbecility",
        "feeblemindedness",
        "simple mania",
        "complicated mania",
        "phantasy madness",
        "delirium tremens",
        "drunken madness",
        "madness from opium",
        "madness from laudanum",
        "madness from mercury",
        "madness from lead poisoning",
        "madness from venereal disease",
        "syphilitic insanity",
        "general paralysis of the insane",
        "madness from fever",
        "brain fever delirium",
        "febrile delirium",
        "acute delirium",
        "phrenitis",
        "rheumatic delirium",
        "delirium from consumption",
        "delirium from dysentery",
        "phantom visions",
        "hallucinatory insanity",
        "auditory hallucinations",
        "visual hallucinations",
        "delusions of grandeur",
        "delusions of persecution",
        "delusions of witchcraft",
        "delusions of sorcery",
        "delusions of possession",
        "delusions of poverty",
        "delusions of guilt",
        "delusions of damnation",
        "religious delusions",
        "superstitious delusions",
        "fanatical insanity",
        "prophetic mania",
        "inspiration mania",
        "ecstatic madness",
        "visionary madness",
        "somnambulism",
        "sleepwalking madness",
        "night terrors",
        "incubus/succubus affliction",
        "nightmare disorder",
        "hallucinations in dreams",
        "trance state madness",
        "catalepsy",
        "catatonia",
        "rigid madness",
        "stuporous madness",
        "silent madness",
        "mute lunacy",
        "speechless frenzy",
        "paranoia",
        "monomania persecutoria",
        "monomania religiosa",
        "monomania erotica",
        "monomania homicida",
        "monomania suicida",
        "kleptomania",
        "pyromania",
        "dipsomania",
        "bibliomania",
        "collecting mania",
        "writing mania",
        "scribbling mania",
        "gambling mania",
        "music mania",
        "theatrical mania",
        "political mania",
        "religious mania",
        "patriotic mania",
        "fashion mania",
        "rage disorder",
        "furious madness",
        "violent frenzy",
        "homicidal mania",
        "suicidal mania",
        "paroxysmal rage",
        "fits of fury",
        "fits of despair",
        "fits of laughter",
        "morbid gaiety",
        "morbid joy",
        "pathological weeping",
        "fixed grief",
        "fixed terror",
        "fixed suspicion",
        "fixed jealousy",
        "fixed envy",
        "fixed hatred",
        "fixed superstition",
        "madness of suspicion",
        "madness of jealousy",
        "madness of envy",
        "madness of pride",
        "madness of vanity",
        "madness of ambition",
        "madness of love",
        "madness of lust",
        "madness of hunger",
        "madness of thirst",
        "religious fasting insanity",
        "starvation-induced madness",
        "madness from solitude",
        "madness from captivity",
        "madness from war",
        "madness from battle",
        "shell shock (early description)",
        "nervous exhaustion",
        "neurasthenia",
        "vapors of the womb",
        "hysteric fits",
        "hysteric convulsions",
        "hysteric paralysis",
        "hysteric muteness",
        "hysteric blindness",
        "hysteric choking",
        "hysteric laughter",
        "hysteric sobbing",
        "nervous agitation",
        "nervous palpitations",
        "nervous fainting",
        "nervous spasms",
        "chorea (St. Vitus’s dance)",
        "epileptic fits",
        "epileptic madness",
        "epileptic fury",
        "epileptic stupor",
        "epileptic trance",
        "possession by spirits",
        "bewitchment madness",
        "satanic delusion",
        "demonic frenzy",
        "haunting visions",
        "second sight affliction",
        "ghost-seeing disorder",
        "visionary delusion",
        "oracular madness",
        "prophecy madness",
        "divine madness",
        "lunacy of the full moon",
        "seasonal melancholy",
        "winter depression",
        "summer mania",
        "spring frenzy",
        "autumn melancholy",
        "climacteric madness",
        "madness of old women",
        "witch-mania",
        "wizard-mania",
        "prophet-mania",
        "martyr-mania",
        "conversion madness",
        "revivalist frenzy",
        "religious ecstasy",
        "religious rapture",
        "religious catalepsy",
        "penitential insanity",
        "flagellant frenzy",
        "mystical madness",
        "contemplative stupor",
        "fanatic melancholy",
        "martial frenzy",
        "music-induced trance",
        "dancing mania",
        "tarantism",
        "erotic frenzy",
        "erotic melancholy",
        "amatory frenzy",
        "amatory despair",
        "amatory delusions",
        "amatory jealousy",
        "amatory rage",
        "amatory grief",
        "amatory obsession",
        "amatory compulsion",
        "amatory despair with suicide",
        "amatory rage with violence",
        ] #243
        num=randint(0,100)
        o=randint(0,8)
        if o>1 or not injection_activated:
            j=randint(0,len(mental_illnesses)-1)
            if num<10:
                mental_illness=Geno+" contracted "+mental_illnesses[j]+"."
            else:
                mental_illness=""
        else:
            if o==1:
                mental_illness=dad["Appearance"]["Mental Illness"]
            else:
                mental_illness=mom["Appearance"]["Mental Illness"]
        
        character_code["Appearance"]["Mental Illness"]=mental_illness

        physical_impairments = [
            "amputation of hand", "amputation of arm", "amputation of leg", "amputation of foot",
            "amputation of finger", "amputation of toe", "lost eye", "lost ear", "blindness",
            "partial blindness", "cataracts", "glaucoma", "night blindness", "strabismus",
            "scoliosis", "kyphosis", "lordosis", "hunchback", "clubfoot", "flatfoot",
            "bunions", "arthritis in knees", "arthritis in hips", "arthritis in hands",
            "rheumatism", "joint stiffness", "gout", "polio-induced paralysis", "paraplegia",
            "hemiplegia", "quadriplegia", "cerebral palsy", "muscle atrophy", "limb weakness",
            "fractured collarbone", "healed fractured arm", "healed fractured leg", "chronic back pain",
            "spinal injury", "ruptured disc", "hernia", "inguinal hernia", "umbilical hernia",
            "wrist fracture", "ankle fracture", "hip fracture", "shoulder dislocation",
            "knee dislocation", "elbow dislocation", "frozen shoulder", "tendon injury",
            "ligament tear", "burn scars", "acid burn", "frostbite amputation", "chilblains",
            "gangrene", "osteomyelitis", "tuberculosis of spine", "pott's disease", "rickets",
            "vitamin D deficiency deformities", "osteoporosis", "bowed legs", "knock knees",
            "limp", "gait abnormality", "cerebrovascular accident", "stroke sequelae",
            "paralysis after smallpox", "paralysis after polio", "birth defect: cleft palate",
            "birth defect: club hand", "birth defect: missing limb", "birth defect: webbed fingers",
            "birth defect: webbed toes", "birth defect: scoliosis", "birth defect: spina bifida",
            "loss of teeth", "tooth abscess", "jaw infection", "dental malocclusion",
            "chronic ear infection", "hearing loss", "tinnitus", "muteness", "laryngitis",
            "lost finger", "lost thumb", "lost toe", "hammer toe", "trigger finger",
            "infected wound", "ulcerated leg", "venous ulcer", "arterial ulcer",
            "varicose veins", "edema", "swollen joints", "inflamed joints", "gouty toe",
            "finger deformity from gout", "rheumatoid nodules", "tubercular joint",
            "chronic sinusitis", "nasal deformity", "facial paralysis", "Bell's palsy",
            "paralyzed eyelid", "drooping eyelid", "congenital blindness", "retinal detachment",
            "glaucoma-related vision loss", "cataract-related vision loss", "skin lesions",
            "skin infection", "fungal infection", "scabies", "leprosy", "plague scars",
            "pox scars", "syphilitic sores", "chronic diarrhea leading to weakness",
            "malnutrition-induced weakness", "cachexia", "anemia-related fatigue",
            "scurvy-related bleeding gums", "rickets-related bone deformity", "bowed arms",
            "limb length discrepancy", "pelvic fracture", "hip dysplasia", "knee valgus",
            "knee varus", "arthritis in spine", "disc degeneration", "spondylosis",
            "spondylolisthesis", "facet joint degeneration", "frozen hip", "frozen knee",
            "frozen ankle", "Achilles tendon rupture", "plantar fasciitis", "heel spur",
            "foot drop", "ankle instability", "patellar dislocation", "meniscus tear",
            "shin splints", "bone infection", "osteonecrosis", "avascular necrosis",
            "malunited fracture", "nonunion fracture", "leg length discrepancy",
            "shoulder impingement", "rotator cuff tear", "tennis elbow", "golfer's elbow",
            "carpal tunnel syndrome", "Dupuytren's contracture", "trigger thumb", "hand deformity",
            "finger contracture", "toe contracture", "hammer finger", "claw hand",
            "wrist drop", "foot deformity", "pes cavus", "pes planus", "limb swelling",
            "lymphedema", "vascular disease", "varicose ulcer", "thrombophlebitis",
            "gangrene from frostbite", "chronic cold injury", "amputated finger due to injury",
            "lost toenail due to infection", "skin burn", "scar contracture", "skin flap loss",
            "pressure ulcer", "decubitus ulcer", "chronic leg ulcer", "chronic arm ulcer",
            "muscle contracture", "muscle spasm", "muscle weakness", "foot ulcer",
            "toe deformity", "finger deformity", "nail infection", "fungal toenail",
            "finger joint swelling", "toe joint swelling", "arthritis flare", "rheumatism flare",
            "osteoarthritis", "spinal arthritis", "ankylosing spondylitis", "bone tumor",
            "benign bone growth", "bone cyst", "hip degeneration", "knee degeneration",
            "ankle degeneration", "shoulder degeneration", "elbow degeneration", "hand deformity",
            "finger amputation", "toe amputation", "gangrenous foot", "gangrenous hand",
            "amputated leg", "amputated arm", "foot infection", "hand infection", "joint infection",
            "abscessed limb", "abscessed finger", "abscessed toe", "ulcerated finger",
            "ulcerated toe", "blistered hands", "blistered feet", "burned hands", "burned feet",
            "scarred face", "scarred hands", "scarred legs", "chronic eye infection", "conjunctivitis",
            "keratitis", "uveitis", "eye injury", "corneal ulcer", "eye trauma", "lost eye vision",
            "hearing impairment", "ear trauma", "ear infection leading to deafness", "chronic cough",
            "lung disease", "pneumonia sequelae", "tuberculosis lung damage", "pleurisy",
            "respiratory weakness", "chronic asthma", "chronic bronchitis", "chronic fatigue",
            "weakness due to disease", "malnutrition-related weakness", "frailty in elderly",
            "bedridden state", "paralysis from injury", "partial paralysis", "nerve injury",
            "nerve compression", "sciatica", "facial nerve damage", "cranial injury",
            "skull fracture", "brain injury", "head trauma", "concussion sequelae",
            "epilepsy-related disability", "seizure-related injury", "post-polio syndrome",
            "infected wounds from cuts", "ulcerated wounds", "gangrenous wounds", "fistula",
            "anal fistula", "urinary incontinence", "bowel incontinence", "hemorrhoids",
            "prolapsed organ", "uterine prolapse", "rectal prolapse", "hernia-related pain",
            "abdominal weakness", "digestive disorder causing weakness", "chronic diarrhea",
            "constipation-related weakness", "intestinal obstruction sequelae", "liver disease",
            "cirrhosis", "jaundice-related weakness", "kidney disease", "renal failure sequelae",
            "chronic bladder infection", "bladder stone sequelae", "urinary tract infection sequelae",
            "genital injury", "sexual dysfunction", "phantom limb pain", "chronic pain",
            "post-traumatic pain", "nerve pain", "joint pain", "muscle pain", "bone pain",
            "headache disorder", "migraine", "vertigo", "balance impairment", "dizziness",
            "coordination impairment", "gait abnormality", "limping due to injury", "stiffness",
            "reduced mobility", "difficulty climbing stairs", "difficulty lifting objects",
            "difficulty bending", "difficulty reaching", "difficulty gripping", "difficulty walking",
            "fatigue from physical labor", "weak grip strength", "limited range of motion",
            "spinal deformity", "rib fracture sequelae", "chest wall deformity", "breast injury",
            "thoracic deformity", "shoulder stiffness", "neck stiffness", "cervical spine injury",
            "thoracic spine injury", "lumbar spine injury", "pelvic fracture sequelae",
            "hip dislocation sequelae", "knee injury sequelae", "ankle injury sequelae",
            "foot injury sequelae", "hand injury sequelae", "finger injury sequelae", "toe injury sequelae"
        ] #342
        num=randint(0,100)
        o=randint(0,8)
        if o>1 or not injection_activated:
            j=randint(0,len(physical_impairments)-1)
            if num<10:
                physical_impairment=Geno+" contracted "+physical_impairments[j]+"."
            else:
                physical_impairment=""
        else:
            if o==1:
                physical_impairment=dad["Appearance"]["Physical Impairment"]
            else:
                physical_impairment=mom["Appearance"]["Physical Impairment"]
        character_code["Appearance"]["Physical Impairment"]=physical_impairment
        


        ways_of_walking = [
            "brisk walk", "slow walk", "stroll walk", "saunter walk", "amble walk", "strut walk", "swagger walk",
            "sashay walk", "tiptoe walk", "crawl walk", "shuffle walk", "hobble walk", "limp walk", "waddle walk", "trudge walk",
            "plod walk", "stride walk", "march walk", "pace walk", "meander walk", "wander walk", "sneak walk", "creep walk",
            "skulk walk", "glide walk", "prance walk", "gallop-walk", "slide walk", "stumble walk", "lumber walk",
            "scurry walk", "toddle walk", "trot walk", "swing arms walk", "heel-toe walk", "stoop walk",
            "stooped shuffle walk", "dragging feet", "high-stepping", "tip-toe sneak", "zigzag walk",
            "side-stepping", "diagonal walk", "backward walk", "circle walk",
            "swinging hips walk", "stiff-legged walk", "rolling walk", "slouch walk", "limping stride walk"
        ]
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            walking=ways_of_walking[randint(0,len(ways_of_walking)-1)]
        else:
            if o==1:
                walking=dad["Habits"]["Walking"]
            else:
                walking=mom["Habits"]["Walking"]
        character_code["Habits"]["Walking"]=walking
        

        ## CLOTHES
        # list values [extreme poverty/poverty, unreliable comfort/comfort, wealth/great wealth]
        m_tops={
            "smock":[10,16,0], "tunic":[20,6,10], "undershirt":[10,16,0], "cotte":[5,10,0], "bliaut":[1,12,5],"linen shirt":[8,16,10],
            "silk shirt":[1,2,40]
        }
        m_bottoms={
            "breeches":[30,5,0], "hose":[1,2,40], "braies":[5,49,5], "leg wraps":[15,2,0], "chausses":[0,1,40], "silk hose":[2,35,50]
        }
        m_shoes = {
            "sandals":[40,5,0], "clogs":[25,5,0], "leather shoes":[10,50,0], "turnshoes":[10,50,2], "ankle boots":[3,20,10], 
            "buckled shoes":[3,20,10], "pointed poulaines":[10,30,20],
            "velvet shoes":[0,2,30], "court shoes":[0,1,10]
        }
        m_socks = [
            "wool socks", "knitted socks",
            "long stockings",
            "knee-high stockings", "leather socks"
        ]
        m_overwears = {
            "cloak":[30,5,0], "mantle":[20,10,5], "cape":[10,20,30], "cappa":[5,30,5],
            "surcoat":[0,20,10], "houppelande":[0,10,20], "robe":[0,5,30]
        }
        m_neckwears = {
            "neckcloth":[30,5,0], "scarf":[20,10,0], "hood":[10,20,0], "kerchief":[5,30,5],
            "gorget":[0,20,5], "ruff collar":[0,10,10], "fur collar":[0,5,20], "silk neckcloth":[0,0,30]
        }
        m_hats = {
            "straw hat":[30,0,0], "woollen hat":[20,5,0], "coif":[10,10,0], "phrygian cap":[5,10,0], "hood":[0,20,5],
            "bonnet":[0,30,10], "fur hat":[0,10,20], "jeweled cap":[0,10,30]
        }
        m_belts={
            "thick fabric belt":[30,20,5], "leather belt":[10,35,20], "rope belt":[40,15,5], "thin fabric belt":[20,30,70]
        }
        m_gloves = {
            "three-fingered gloves":[35,15,0], "courtier gloves":[0,5,45], "luxury gloves":[0,0,55], "leather gloves":[5,40,0],
            "fingerless gloves":[10,15,0]
        }
        m_bags= {
            "belt bag":[1,40,0], "belt pouch":[45,10,0], "shoulder flatsack":[20,10,0], "snapsack":[20,2,0], "haversack":[12,8,0], "shoulder bag":[2,30,0],
            "no bag":[0,0,100]
        } # Nobles don't have bags
        m_accs = {
            #appropriate for all

            "knife":[171,23,7], "push-dagger":[91,23,7], "stiletto":[91,23,7], "bollock dagger":[91,23,7],
            "parrying dagger":[91,23,7], "boot dagger":[91,23,7], "mug strap":[171,23,0],
            
            "brassknuckles belt pendant":[8,23,20], "belt hanger":[8,23,20],
            "swordbreaker dagger":[8,23,20], "keys":[8,23,20], "brooch":[8,23,20], "cloak clasp":[8,23,20], "signet ring":[8,23,20], 
            "walking staff":[8,43,20],
            "spurs":[8,23,20], "rosary":[8,43,20], "metal badge":[8,23,20],
            
            "jeweled rings":[3,15,43], "snuff box":[3,15,43], "medal":[3,15,43], "chatelaine":[3,15,43], "lace cravat":[3,15,43],
            #appropriate only to aristocrats
            "cutlass":[3,15,43], "saber":[3,15,43], "long rifle":[3,15,43],
            "naval dagger":[3,15,43], "hirschfanger":[3,15,43], "bastard sword":[6,15,43], "blunderbuss":[3,15,43], "charlesville musket":[3,15,43], 
            "flintflock revolver":[3,15,43]
        }
        
        f_tops={
            "chemise":[30,5,0], "kirtle":[20,15,0], "cotehardie":[10,30,10], "bliaut":[5,15,20], "houppelande":[0,5,30]
        }
        f_bottoms={
            "classic bloomers":[30,5,0], "frill petticoat":[1,5,40], "lace bloomers":[5,40,35],
            "long bloomers":[2,35,3],"ruffle bloomers":[5,10,10],
            "classic petticoat":[12,1,0], "luxury petticoat":[0,1,12]
        }
        f_shoes = {
            "leather shoes":[30,5,10], "turnshoes":[20,20,0], "ankleboots":[10,30,5], "pattens":[0,20,10], "silk shoes":[0,5,20], 
            "jeweled shoes":[0,0,30]
        }
        f_socks = [
            "stockings", "legwarmers"
        ]
        f_overwears = {
            "cloak":[30,10,0], "mantle":[15,20,10], "surcoat":[2,20,20], "tabard":[0,5,30]
        }
        f_neckwears = {
            "shawl":[70,16,4], "neckbrooch":[0,16,6], "pearl necklace":[0,16,24],
            "necklace":[10,30,15],
            "bowtie":[25,10,0]
        }
        f_hats = {
            "coif":[30,5,0], "veil":[20,10,0], "wimple":[10,20,0], "barbette":[5,30,10], "fillet":[0,10,20],
            "circlet":[0,0,30]
        }
        f_belts={
            "thick fabric belt":[70,80,20], "leather belt":[15,5,0], "rope belt":[10,1,0], "thin fabric belt":[5,14,80]
        }
        f_gloves = {
            "three-fingered gloves":[35,15,0], "luxury gloves":[0,5,95],
            "fingerless gloves":[10,15,0]
        }
        f_bags= {
            "belt bag":[1,5,0], "belt pouch":[44,5,0], "shoulder flatsack":[10,1,0], "snapsack":[20,0,0], "haversack":[12,1,0], "shoulder bag":[2,1,0],
            "no bag":[0,50,100], "stringpouch":[0,10,0], "pearl pouch":[1,7,0], "flatpouch":[0,10,0], "waist pouch":[10,10,0]
        } # Nobles don't have bags
        f_accs = {
            #appropriate for all

            "knife":[171,23,7], "copper_pin":[91,23,7], "handkerchief":[91,23,7], "flower pin":[91,23,7],
            "half net":[91,23,7], "hair net":[91,23,7], "mug strap":[171,23,0],
            
            "girdle":[8,23,20], "ribboned veil":[8,23,20],
            "ribbon band":[8,23,20], "keys":[8,23,20], "classic brooch":[8,23,20], "fan":[8,23,20], "signet ring":[8,23,20], 
            "locket":[8,43,20],
            "earpiece":[8,23,20], "rosary":[8,23,20], "metal badge":[8,23,20],
            
            "mirror":[2,5,20],"grooming kit":[1,5,20],
            "chain brooch":[3,15,43], "ribbon brooch":[3,15,43], "reliquary pendant":[3,15,23], "jeweled rings":[3,15,23],
            #appropriate only to aristocrats
            "flower band":[3,5,23], "net clasp":[3,15,43], "hair pearls":[3,15,43],
            "pearl shoulder":[3,15,43], "pearl band":[0,15,23], "shoulder ruffles":[3,15,43], "partlet":[3,15,23], "chatelaine":[3,15,43], 
            "muffs":[3,15,23]
        } 
        


        if networth=="extreme poverty" or networth=="poverty":
            z=0
        elif networth=="unreliable comfort" or networth=="comfort":
            z=1
        else:
            z=2
        

        all_m=[[m_tops,"top"], [m_bottoms,"bottom"], [m_shoes,"shoes"], [m_overwears,"overwear"], 
            [m_neckwears,"neckwear"], [m_hats,"hat"], [m_belts,"belt"], [m_gloves,"gloves"], [m_bags,"bag"]]
        all_f=[[f_tops,"top"], [f_bottoms,"bottom"], [f_shoes,"shoes"], [f_overwears,"overwear"], 
            [f_neckwears,"neckwear"], [f_hats,"hat"], [f_belts,"belt"], [f_gloves,"gloves"], [f_bags,"bag"]]
        wardrobe={
            "top":"", "bottom":"", "shoes":"", "overwear":"", "neckwear":"", "hat":"", "belt":"", "gloves":"", "bag":"", "socks":"", "accs":[]
        }


        if Geno=="He":
            wardrobe["socks"]=m_socks[randint(0,len(m_socks)-1)]

            for j in range(len(all_m)):
                total=0
                for i in all_m[j][0]:
                    total+=all_m[j][0][i][z]

                x=randint(1,total)
                y=0
                for i in all_m[j][0]:
                    x-=y
                    if x<=all_m[j][0][i][z] and x>0:
                        wardrobe[all_m[j][1]]=i
                    y=all_m[j][0][i][z]

            
            a=randint(0,3)
            for j in range(a):
                total=0
                for i in m_accs:
                    total+=m_accs[i][z]
                x=randint(1,total)
                y=0
                for i in m_accs:
                    if x<=m_accs[i][z] and x>0:
                        wardrobe["accs"].append(i)
                    x-=m_accs[i][z]
        else:
            wardrobe["socks"]=f_socks[randint(0,len(f_socks)-1)]

            for j in range(len(all_f)):
                total=0
                for i in all_f[j][0]:
                    total+=all_f[j][0][i][z]
                x=randint(1,total)
                y=0
                for i in all_f[j][0]:
                    x-=y
                    if x<=all_f[j][0][i][z] and x>0:
                        wardrobe[all_f[j][1]]=i
                    y=all_f[j][0][i][z]

            
            a=randint(0,3)
            for j in range(a):
                total=0
                for i in f_accs:
                    total+=f_accs[i][z]
                x=randint(1,total)
                y=0
                for i in f_accs:
                    if x<=f_accs[i][z] and x>0:
                        wardrobe["accs"].append(i)
                    x-=f_accs[i][z]


        L_palette= [
            "faded pink","light sienna","dark sienna","faded orange","copper","faded sienna","faded red","dull red","brick red","reddish brown","rust",
            "chocolate brown", "dark brown", "light brown", "grayish brown", "light grayish brown", "dark grayish brown", "yellowish brown", "auburn",
            "pale brown","off-white","yellowish white","beige","bright yellow", "straw yellow", "dull gold", "faded yellow","dark yellow","light yellow",
            "light gray", "gray", "dark gray", "heather gray", "light gray", "gray", "dark gray", "heather gray", "true black", "black", "faded black", 
            "reddish black","brown black","off-black", "brown green","dull green", "olive green", "moss green", "bluish green", "pale blue", "sky blue",
            "dull indigo","faded blue","light teal", "denim blue","dark denim blue", "dull blue", "grayish blue","medium blue", "deep indigo","brownish brown purple",
            "heather","reddish blue"
        ]
        H_palette= [
            "pure white", "ivory", "cream", "eggshell", "pale beige", "champagne", "light tan", "beige",
            "golden beige", "warm taupe", "camel", "caramel", "light ochre", "golden ochre", "honey",
            "butter yellow", "lemon yellow", "saffron yellow", "bright mustard", "goldenrod", "marigold", "canary yellow", "sunflower",
            "bright orange", "tangerine", "apricot", "coral", "peach", "flame", "burnt orange", "copper",
            "vermillion", "madder red", "cochineal red", "scarlet", "crimson", "ruby", "wine red", "burgundy",
            "brick red", "rust red", "cherry red", "pomegranate red", "rose", "fuchsia", "cerise", "magenta",
            "light pink", "blush", "salmon", "bubblegum pink", "dusty rose", "carnation", "petal pink", "flushed pink",
            "pale blue", "sky blue", "cornflower blue", "powder blue", "baby blue", "ice blue", "light teal", "soft cyan",
            "royal blue", "cobalt", "azure", "indigo", "navy", "deep sapphire", "peacock blue", "turquoise",
            "teal", "sea green", "emerald", "forest green", "leaf green", "olive green", "jade green", "bright moss",
            "sage green", "mint green", "lime green", "chartreuse", "bright olive", "apple green", "pale pistachio", "spring green",
            "lavender", "lilac", "pale violet", "mauve", "amethyst", "heather", "wisteria", "soft plum",
            "violet", "royal purple", "deep purple", "eggplant", "aubergine", "mulberry", "damson", "grape",
            "brown", "chocolate", "dark umber", "cinnamon", "coffee", "espresso", "mocha", "burnt sienna",
            "tan", "khaki", "camel", "beige-gray", "warm gray", "stone", "pewter", "slate",
            "gray-blue", "steel", "charcoal", "graphite", "smoky gray", "light gray", "cloud gray", "silver",
            "black", "jet black", "onyx", "soft black", "ink", "coal", "midnight", "shadow",
            "ivory-gold", "pale gold", "antique gold", "rose gold", "bronze", "copper-gold", "gilded beige", "golden tan",
            "cerulean", "turquoise blue", "aquamarine", "deep teal", "teal-green", "forest teal", "sapphire-teal", "jade teal",
            "cranberry", "raspberry", "currant", "claret", "oxblood", "maroon", "ruby wine", "mahogany",
            "faded pink", "dusty rose", "powder rose", "rosewood", "coral red", "salmon pink", "peach rose", "apricot pink",
            "soft lavender", "lavender mist", "lilac haze", "violet gray", "plum shadow", "heather purple", "amethyst mist", "wisteria haze",
            "deep ocean blue", "royal navy", "indigo night", "cobalt night", "peacock feather", "midnight blue", "sapphire night", "denim royal",
            "emerald night", "forest night", "pine deep", "olive jewel", "jade jewel", "mint jewel", "chartreuse jewel", "spring jewel",
            "golden saffron", "amber", "honey gold", "marigold jewel", "bright ochre", "sun gold", "citrine", "topaz"
        ] #150
    
        t=randint(3,5)
        palette=[]
        x=randint(0,2)
        if x==1:
            palette.append(eye_color)
        x=randint(0,2)
        if x==1:
            palette.append(hair_color)
        if networth=="wealth" or networth=="great wealth":
            for i in range(t):
                palette.append(H_palette[randint(0,len(H_palette)-1)])
        else:
            for i in range(t):
                palette.append(L_palette[randint(0,len(L_palette)-1)])

        def assign_color(plt:list,n:int):
            weights_map = {
                1:[100],
                2:[60,40],
                3: [50, 35, 15],
                4: [45, 30, 20, 5],
                5: [40, 30, 20, 5, 5],
                6: [35, 25, 20, 10, 5, 5],
                7: [30, 20, 20, 10, 10, 5, 5],
        }
            if n!=1:
                weights = weights_map[n-1]
            else:
                weights = weights_map[n]
            ucolors = random.sample(plt, n)

            return dict(zip(ucolors, weights))
        palette=assign_color(palette, len(palette))

        # Dye the Clothes

        dyes={
            "top":"", "bottom":"", "shoes":"", "overwear":"", "neckwear":"", "hat":"", "belt":"", "gloves":"", "bag":"", "socks":"", "accs":[]
        }
        for i in dyes:
            y=0
            if type(dyes[i]) != list:
                x=randint(1,100)
                for color in palette:
                    x-=y
                    if x<=palette[color] and x>0:
                        dyes[i]=color
                    y=palette[color]
        for acc in range(len(wardrobe["accs"])):
            x=randint(1,100)
            dyes["accs"].append(random.choice(list(palette.keys())))
                



        # Habits
        tics = [
            "nail biting", "hair twisting", "foot tapping", "leg bouncing", "pencil tapping",
            "lip biting", "cheek biting", "knuckle cracking", "gum chewing", "eye rubbing",
            "nose touching", "ear rubbing", "finger snapping", "hand fidgeting", "pen clicking",
            "desk drumming", "finger twirling", "eyebrow raising", "nose scrunching", "lip licking",
            "teeth grinding", "jaw clenching", "throat clearing", "sniffling", "sighing",
            "humming", "whistling", "hair pulling", "shirt tugging", "collar adjusting",
            "belt adjusting", "watch fiddling", "ring spinning", "neck rubbing", "head scratching",
            "beard stroking", "glasses adjusting", "ear tugging", "chin rubbing", "face touching",
            "wrist cracking", "ankle cracking", "shoulder shrugging", "knuckle rubbing", "eye blinking",
            "rapid blinking", "tongue clicking", "lip pursing", "finger drumming", "foot shuffling",
            "leg shaking", "toe tapping", "knee bobbing", "lip chewing", "hair smoothing",
            "shirt smoothing", "jewelery fidgeting", "shoe tapping", "ankle bouncing", "arm crossing",
            "neck stretching", "ear scratching", "nose rubbing", "fist clenching", "finger biting",
            "finger picking", "scalp scratching", "eye rubbing", "temple rubbing", "lip smacking",
            "hand wringing", "palm rubbing", "ear covering", "hair flipping", "gum popping",
            "lip peeling", "skin picking", "cuticle picking", "finger twisting", "sock adjusting",
            "shoe adjusting", "pant leg adjusting", "coughing", "sneezing", "snorting",
            "tongue biting", "lip popping", "lip sucking", "hand clenching", "hand flexing",
            "eye squinting", "eye widening", "face grimacing", "eyebrow furrowing", "hand rubbing",
            "lip blowing", "raspberry blowing", "nose flaring", "finger flicking", "hand flapping",
            "shirt buttoning", "shirt unbuttoning", "zipper fiddling", "pocket fiddling", "hand squeezing",
            "toe wiggling", "hair brushing", "beard scratching", "beard twirling", "mustache twisting",
            "ear flicking", "nose wiping", "forehead rubbing", "neck rubbing", "collar pulling",
            "clothing stretching", "button fidgeting", "seam rubbing", "shoelace tightening", "shoelace loosening",
            "sleeve pulling", "sleeve rolling", "hand snapping", "tongue wagging", "cheek sucking",
            "lip twitching", "eye twitching", "shoulder rubbing", "arm rubbing", "chest rubbing",
            "stomach rubbing", "wrist tapping", "finger circling", "hand waving", "foot dragging",
            "heel bouncing", "toe pointing", "foot flexing", "hand spinning", "arm stretching",
            "finger wiggling", "eye darting", "eye rolling", "head tilting", "head nodding",
            "head shaking", "chin tapping", "forehead tapping", "cheek tapping", "lip rubbing",
            "nose picking", "tongue rubbing", "tongue rolling", "tongue poking", "jaw stretching",
            "neck popping", "back cracking", "shoulder popping", "wrist flicking", "fist tapping",
            "hand slapping", "fist pounding", "ear rubbing", "finger curling", "finger crossing",
            "toe crossing", "ankle crossing", "leg crossing", "leg uncrossing", "hair playing",
            "hair flicking", "hair patting", "face patting", "thigh tapping", "knee slapping",
            "nose pressing", "lip stretching", "lip tapping", "teeth tapping", "tongue snapping",
            "lip nibbling", "tongue flicking", "throat rubbing", "neck fiddling", "jaw rubbing",
            "chin scratching", "hand chopping", "finger snapping", "fingernail rubbing", "knuckle tapping",
            "foot swinging", "knee knocking", "toe flexing", "heel tapping", "foot bouncing",
            "shoe shuffling", "ankle rotating", "foot rotating", "calf rubbing", "shin rubbing",
            "hip shifting", "shoulder rotating", "arm rotating", "wrist rotating", "finger tapping",
            "finger sliding", "finger spreading", "hand waving", "hand swinging", "arm swinging",
            "ear bending", "nose bending", "lip bending", "tongue bending", "cheek bending",
            "jaw clicking", "jaw moving", "lip popping", "cheek puffing", "cheek deflating",
            "tongue twisting", "tongue curling", "tongue folding", "lip popping", "lip flapping",
            "nose sniffing", "nose wiggling", "ear wiggling", "eyebrow wiggling", "forehead furrowing",
            "eye peeking", "eye squinting", "eye glaring", "eye staring", "eye darting",
            "finger pointing", "finger fiddling", "hand pointing", "wrist snapping", "ankle snapping",
            "toe snapping", "toe pointing", "heel clicking", "foot stomping", "hand clapping",
            "finger clapping", "thumb tapping", "thumb rubbing", "thumb twisting", "thumb popping",
            "thumb snapping", "thumb biting", "thumb sucking", "thumb fiddling", "thumb flicking",
            "hair chewing", "hair sniffing", "hair biting", "hair plucking", "hair breaking",
            "skin rubbing", "skin scratching", "skin picking", "scab picking", "scar touching",
            "wound touching", "bandage picking", "tattoo touching", "scar rubbing", "bruise rubbing",
            "beard grooming", "mustache grooming", "eyebrow grooming", "eyelash touching", "ear cleaning",
            "nose cleaning", "lip cleaning", "tooth tonguing", "tooth flicking", "tooth tapping",
            "lip scraping", "lip rubbing", "mouth wiping", "chin wiping", "neck wiping",
            "forehead wiping", "temple tapping", "temple rubbing", "cheek rubbing", "jaw flexing",
            "neck flexing", "shoulder flexing", "arm flexing", "hand flexing", "finger flexing"
        ] #295
        o=randint(0,4)
        if o>1 or not injection_activated:
            tic=tics[randint(0,len(tics)-1)]
        else:
            if o==1:
                tic=dad["Habits"]["Tic"]
            else:
                tic=mom["Habits"]["Tic"]
        character_code["Habits"]["Tic"]=tic
        


        ## HABITS
        eating_habits = [
            "eating quickly", "eating slowly", "snacking late at night", "skipping breakfast", "overeating",
            "undereating", "emotional eating", "stress eating", "mindless eating", "binge eating",
            "grazing throughout the day", "always finishing plate", "eating in front of tv", "eating while working", "eating while driving",
            "ordering takeout often", "frequent fast food meals", "eating out frequently", "eating at desk", "eating in bed",
            "eating standing up", "eating on the go", "eating at irregular times", "late night meals", "nighttime snacking",
            "skipping lunch", "skipping dinner", "snacking between meals", "constant nibbling", "portion control issues",
            "eating oversized portions", "second servings", "always having dessert", "sweet tooth", "salty food cravings",
            "spicy food cravings", "fried food preference", "processed food preference", "low vegetable intake", "low fruit intake",
            "high sugar intake", "high salt intake", "high fat intake", "overeating at buffets", "overeating at parties",
            "eating when not hungry", "eating out of boredom", "emotional snacking", "reward eating", "comfort eating",
            "eating leftovers excessively", "clean plate habit", "eating family style", "frequent snacking", "constant grazing",
            "not chewing enough", "chewing too quickly", "drinking while eating", "eating dessert first", "drinking soda with meals",
            "relying on energy drinks", "relying on coffee", "skipping hydration", "eating lots of bread", "high carb intake",
            "high protein intake", "low protein intake", "low carb intake", "low fiber intake", "low dairy intake",
            "high dairy intake", "skipping vegetables", "skipping fruits", "ignoring portion sizes", "eating too many condiments",
            "eating while distracted", "mindful eating practice", "not practicing mindful eating", "guilt eating", "overeating when stressed",
            "fast chewing", "slow chewing", "chewing loudly", "talking while eating", "messy eating",
            "picky eating", "refusing vegetables", "refusing fruits", "preferring meat-heavy meals", "preferring vegetarian meals",
            "vegan eating habits", "vegetarian eating habits", "keto eating habits", "paleo eating habits", "intermittent fasting",
            "frequent dieting", "yo yo dieting", "low calorie restriction", "high calorie intake", "meal skipping",
            "eating only one meal a day", "eating multiple small meals", "snack box habit", "protein shake reliance", "meal replacement reliance",
            "frequent cheat meals", "cheat day habit", "sugar free dieting", "low sugar dieting", "sugar addiction",
            "salt addiction", "fried food addiction", "junk food addiction", "dessert addiction", "fast food addiction",
            "eating before bed", "eating after workout", "pre workout snacks", "post workout snacks", "eating too much fiber",
            "eating too little fiber", "eating gluten free", "lactose free diet", "dairy heavy diet", "plant based diet",
            "raw food diet", "processed food diet", "frozen meal reliance", "microwave meal reliance", "packaged snack habit",
            "sugary drink habit", "alcohol with meals", "wine pairing habit", "beer with meals", "cocktails with meals",
            "meal prepping habit", "no meal prep habit", "portioning meals ahead", "random meal choices", "impulsive eating",
            "planned eating", "eating same foods daily", "eating variety daily", "trying new foods", "avoiding new foods",
            "food avoidance habit", "fear of new foods", "texture sensitivity", "flavor sensitivity", "temperature sensitivity",
            "hot food preference", "cold food preference", "lukewarm food preference", "room temperature eating", "microwaving food often",
            "not reheating food", "reheating leftovers", "eating leftovers cold", "eating leftovers often", "avoiding leftovers",
            "eating with hands", "using utensils always", "using chopsticks", "eating finger foods", "eating family meals",
            "eating alone often", "eating socially", "eating silently", "noisy eating", "slurping habit",
            "licking fingers", "double dipping", "sharing plates", "refusing to share plates", "preferring buffets",
            "preferring a la carte", "eating fast casual meals", "fine dining habit", "street food habit", "food truck eating",
            "farmers market eating", "grocery store samples", "tasting everything", "food sampling", "recipe experimentation",
            "cooking daily", "never cooking", "eating raw snacks", "eating high sugar snacks", "eating protein snacks",
            "protein bar habit", "granola bar habit", "fruit snack habit", "candy snack habit", "nut snacking",
            "seed snacking", "trail mix habit", "chips habit", "popcorn snacking", "ice cream snacking",
            "frozen dessert snacking", "pastry snacking", "cookie snacking", "cake snacking", "pie snacking",
            "eating breakfast daily", "skipping breakfast regularly", "heavy breakfast habit", "light breakfast habit", "continental breakfast habit",
            "cereal eating habit", "oatmeal eating habit", "smoothie habit", "juice drinking habit", "coffee breakfast habit",
            "tea breakfast habit", "toast eating habit", "pancake eating habit", "waffle eating habit", "bacon breakfast habit"
        ] #220
        danger_reactions = [
            "fight", "flight", "freeze", "fawn", "tonic immobility", "hypervigilance", "startle response", "screaming", "crying out",
            "calling for help", "running away", "hiding", "crouching", "ducking", "dropping to the ground", "seeking cover", "curling into a ball",
            "covering head", "covering ears", "covering face", "shielding with arms", "closing eyes", "holding breath", "hyperventilating", "shaking",
            "trembling", "paralysis", "dissociation", "mental blanking", "shutting down", "staring blankly", "wide eyed staring", "pupil dilation",
            "adrenaline surge", "tunnel vision", "auditory exclusion", "rapid heartbeat", "cold sweats", "dry mouth", "clenching fists", "baring teeth",
            "growling", "yelling", "throwing objects", "attacking physically", "pushing away threat", "grabbing a weapon", "seeking a weapon",
            "grabbing nearby object", "self defense stance", "aggressive posture", "verbal aggression", "threatening verbally", "screaming threats",
            "charging at threat", "chasing threat", "fighting back", "retaliating", "counter attacking", "flight reflex", "escaping quickly",
            "bolting", "sprinting", "dodging", "jumping away", "slipping away", "climbing to safety", "running for cover", "diving for safety",
            "driving away", "hiding under furniture", "hiding behind object", "camouflaging", "blending into surroundings", "holding still",
            "slow retreat", "strategic withdrawal", "finding an exit", "door locking", "window locking", "fleeing silently", "panicked running",
            "erratic movements", "hyperalert scanning", "darting eyes", "head turning rapidly", "looking for escape routes", "searching for exits",
            "searching for help", "screaming for help", "calling 911", "calling authorities", "alerting others", "warning others", "protecting others",
            "shielding others", "grabbing loved ones", "carrying children", "herding others to safety", "human shield behavior", "self sacrifice",
            "putting oneself in danger", "heroic charge", "altruistic action", "distracting threat", "luring away danger", "sacrificial diversion",
            "pleading with attacker", "begging for mercy", "offering compliance", "submissive posture", "averting gaze", "hands up submission",
            "playing dead", "feigning unconsciousness", "faking injury", "feigning weakness", "whimpering", "crying softly", "begging quietly",
            "surrendering", "giving up possessions", "placating attacker", "apologizing profusely", "soothing tone", "verbal deescalation",
            "offering escape route", "fawning behavior", "complimenting attacker", "over compliance", "flattery", "agreeing with attacker",
            "making oneself small", "self blame statements", "excessive politeness", "placating laughter", "trying to calm threat", "hugging attacker",
            "grabbing attacker compassionately", "empathy toward attacker", "flight freeze mix", "fight freeze mix", "fight fawn mix",
            "flight fawn mix", "freeze fawn mix", "fight flight mix", "fight flight freeze mix", "fight freeze fawn mix", "flight freeze fawn mix",
            "fight flight fawn mix", "fight flight freeze fawn mix", "partial freeze with motion", "running while shaking", "frozen with head turning",
            "fight response with tears", "aggressive screaming with fear", "hesitant retreat", "retreat while attacking", "lunging while crying",
            "attacking while pleading", "pleading while retreating", "moving away while apologizing", "hesitant charge", "charging then stopping",
            "stuttered retreat", "screaming then silence", "freezing then bolting", "bolting then freezing", "fight then flight", "flight then fight",
            "freezing then fighting", "freezing then fleeing", "startle then attack", "startle then retreat", "startle then hide", "fight with sobbing",
            "flight with sobbing", "freeze with sobbing", "fawn with sobbing", "panic laughter", "hysterical laughter", "inappropriate smiling",
            "nervous giggling", "manic behavior", "delayed reaction", "sudden collapse", "fainting", "vomiting from fear", "urinating from fear",
            "defecating from fear", "screaming nonstop", "silent panic", "silent crying", "silent trembling", "blank expression", "rigid body posture",
            "rocking back and forth", "self soothing movements", "holding self tightly", "covering vital areas", "head tucking", "curled posture",
            "pressing into walls", "hiding in corners", "cowering in fear", "frozen smile", "freezing mid action", "pausing mid movement", "delayed fleeing",
            "hesitating at exits", "fumbling at locks", "fumbling with keys", "dropping objects in fear", "clumsiness from fear", "hyperfocus on threat",
            "fixating on escape route", "scanning for weapons", "grabbing improvised weapons", "throwing random objects", "panicked speech",
            "rapid speaking", "nonsensical talking", "praying aloud", "chanting", "self pep talk", "verbal repetition", "shouting for loved ones",
            "calling for parents", "calling for partner", "calling for children", "protective shouting", "ordering others to hide", "giving commands",
            "hyper functional mode", "clear headed in crisis", "numbing out", "emotionless reaction", "calm freeze", "controlled breathing under threat",
            "combat stance", "combat breathing", "verbal intimidation", "threat display", "throwing body weight forward", "charging without thought"
        ] #245
        club_relations= [
            "wants to, yet afraid to, join a", "dreams of joining a", "will soon join a", "is trying to join a",
            "tried multiple times, but keeps failing, to join a", "struggles to join a", "loves "+gender[2], "founded a",
            "glorifies "+gender[2], "glamorises "+gender[2], "is apart of an amateur", "is a fan, but not apart, of",
            "has been harassed lately by a", "is fleeing a", "once tried, but gave up, to join a", "hesitates, because of reputation, to join a",
            "has been invited to a", "has been invited to, but doesnt want to join, a", "has been encouraged to join, but is reluctant to, a",
            "keeps switching clubs, and is currently in a", "is apart of many clubs, with "+gender[2]+" main club being a","hates it but keeps going to"
        ] #22
        m_clubs = [
            "fencing club", "boxing club", "archery club", "falconry club", "hunting club",
            "horse riding club", "equestrian club", "dressage club", "polo club", "jousting club",
            "swordsmanship club", "dueling club", "military drill club", "marksmanship club", "gun club",
            "rifle club", "pistol shooting club", "crossbow club", "bow hunting club", "boating club",
            "rowing club", "sailing club", "yachting club", "canoeing club", "kayaking club",
            "angling club", "fishing club", "fly fishing club", "game fishing club", "whaling club",
            "skating club", "ice skating club", "curling club", "sledding club", "snowshoe club",
            "skiing club", "hiking club", "mountaineering club", "climbing club", "exploration club",
            "walking club", "rambling club", "cycling club", "early cycling club", "carriage racing club",
            "horse racing club", "fox hunting club", "game hunting club", "deer hunting club", "bird hunting club",
            "game breeding club", "hawking club", "falcon training club", "animal tracking club", "dog breeding club",
            "dog hunting club", "hound training club", "greyhound racing club", "dog racing club", "sheep herding club",
            "bull baiting club", "bear baiting club", "cockfighting club", "animal baiting club", "animal exhibition club",
            "archaeology club", "natural history club", "mineralogy club", "geology club", "botany club",
            "gardening club", "herb study club", "flower cultivation club", "orchard club", "vineyard club",
            "winemaking club", "beer brewing club", "mead brewing club", "distilling club", "coffee club",
            "tea club", "chocolate drinking club", "culinary club", "cookery club", "pastry club",
            "baking club", "confectionery club", "sugar crafting club", "food tasting club", "wine tasting club",
            "ale tasting club", "rum tasting club", "cigar tasting club", "pipe smoking club", "tobacco club",
            "chess club", "draughts club", "backgammon club", "card playing club", "whist club",
            "gambling club", "dice gaming club", "billiards club", "snooker club", "skittles club",
            "bowls club", "lawn bowls club", "croquet club", "quoits club", "target throwing club",
            "knife throwing club", "axe throwing club", "ring tossing club", "dart throwing club", "archery target club",
            "calligraphy club", "penmanship club", "handwriting club", "writing society", "poetry club",
            "literary club", "reading society", "book discussion club", "library society", "printing club",
            "publishing club", "engraving club", "etching club", "copperplate engraving club", "woodcut engraving club",
            "illustration club", "cartography club", "map making club", "navigation club", "astronomy club",
            "stargazing club", "astrology club", "mathematics society", "geometry club", "mechanics society",
            "invention club", "engineering society", "instrument making club", "clock making club", "watch making club",
            "metalworking club", "blacksmithing club", "sword making club", "armor making club", "gun making club",
            "shipbuilding club", "boat building club", "carpentry club", "wood carving club", "woodturning club",
            "sculpture club", "marble carving club", "stone carving club", "ceramics club", "pottery club",
            "porcelain painting club", "china painting club", "tile painting club", "mosaic club", "glassblowing club",
            "stained glass club", "glass engraving club", "silversmithing club", "goldsmithing club", "jewelry making club",
            "lace making club", "embroidery club", "needlework club", "quilting club", "textile weaving club",
            "spinning club", "knitting club", "crochet club", "rug making club", "tapestry club",
            "costume making club", "millinery club", "hat making club", "shoemaking club", "leatherworking club",
            "bookbinding club", "book restoration club", "calligrapher guild", "printer guild", "artist guild",
            "portrait painting club", "landscape painting club", "historical painting club", "oil painting club", "watercolor club",
            "sketching club", "drawing club", "figure drawing club", "still life club", "life drawing club",
            "theater society", "playwriting club", "acting club", "oratory society", "debating society",
            "music club", "chamber music club", "opera society", "singing society", "choral society",
            "instrumental society", "harpsichord club", "violin club", "flute club", "drumming club"
        ] #215 # 5% l, 17% m, 50% b, 70% a
        f_clubs = [
            "sewing circle", "knitting circle", "embroidery circle", "lace making circle", "quilting circle",
            "needlework guild", "flower arranging society", "gardening club", "herbalism circle", "cooking circle",
            "baking society", "pastry making circle", "confectionery club", "preserving club", "jam and jelly society",
            "bread baking circle", "wine making club", "tea club", "coffee appreciation society", "literary circle",
            "poetry society", "reading circle", "book discussion group", "writing circle", "painting circle",
            "watercolor society", "portrait painting circle", "drawing circle", "calligraphy club", "music circle",
            "choir group", "singing circle", "instrumental music society", "harpsichord circle", "piano circle",
            "folk music society", "ballet circle", "dance society", "theater discussion circle", "playwriting circle",
            "acting discussion group", "debating circle", "oratory society", "philosophy discussion circle", "charity society",
            "volunteering circle", "mutual aid society", "women's relief club", "community service circle", "aid for widows society",
            "temperance society", "moral reform circle", "social reform society", "education advocacy circle", "literacy circle",
            "feminist discussion group", "women's rights society", "lecture society", "public speaking circle", "science discussion group",
            "astronomy discussion circle", "natural history society", "botany circle", "herbal study group", "gardening society",
            "animal welfare circle", "pet care discussion group", "dog care society", "cat care circle", "horse care society",
            "calligraphy circle", "stationery society", "letter writing circle", "correspondence society", "poetry reading circle",
            "literary criticism circle", "book publishing discussion group", "publishing society", "printing circle", "illustration club",
            "sketching society", "story illustration circle", "drama discussion group", "historical reenactment circle", "folk tale society",
            "mythology discussion group", "debate circle", "community leadership circle", "civic engagement society", "charity planning circle",
            "fundraising society", "event planning circle", "social etiquette circle", "manners society", "domestic science club",
            "childcare discussion circle", "parenting society", "midwifery discussion group", "health and wellness circle", "nutrition society",
            "herbal remedies circle", "physical therapy discussion group", "self-soothing practices circle", "prayer circle", "meditation circle",
            "personal education circle", "history discussion group", "geography discussion circle", "language learning circle", "translation society",
            "crafting circle", "needlepoint circle", "tatting circle", "crochet circle", "beadwork circle",
            "jewelry making society", "silversmithing discussion group", "goldsmithing circle", "home decor discussion circle", "interior design circle",
            "quilting society", "patchwork circle", "seamstress circle", "millinery circle", "hat making society",
            "costume design circle", "fashion discussion group", "historical costume society", "photography discussion circle", "illustration circle",
            "storytelling circle", "folk tale discussion group", "philosophy discussion circle", "oratory circle", "civic discussion circle",
            "activism discussion group", "social justice circle", "charity volunteer circle", "aid society", "community outreach circle",
            "literacy circle", "adult education society", "women's school circle", "science discussion circle", "astronomy circle",
            "botany society", "natural sciences discussion circle", "zoology circle", "gardening club", "herbal study circle",
            "animal welfare circle", "environmental discussion group", "conservation society", "bird watching circle", "animal care circle",
            "storytelling club", "songwriting circle", "lyric writing society", "playwriting discussion circle", "dramatic reading circle",
            "poetry publication circle", "book discussion club", "printing society", "publishing circle", "drama club",
            "theater discussion circle", "storytelling society", "historical reenactment circle", "folk tale society", "literature discussion group",
            "letter writing circle", "correspondence club", "poetry reading society", "domestic science circle", "crafting society",
            "sewing club", "knitting club", "embroidery society", "quilting club", "needlework circle",
            "lace making society", "flower arranging club", "gardening circle", "herbalism society", "cooking club",
            "baking circle", "pastry making club", "confectionery circle", "preserving club", "bread baking society",
            "jam and jelly club", "tea society", "coffee club", "literary society", "poetry circle",
            "reading society", "book discussion circle", "writing society", "painting society", "watercolor club",
            "portrait painting society", "drawing club", "calligraphy society", "music society", "choir circle",
            "singing society", "instrumental music circle", "harpsichord society", "piano society", "folk music circle",
            "ballet society", "dance circle", "theater society", "playwriting club", "acting society",
            "debating society", "oratory club", "philosophy society", "charity club", "volunteering society",
            "mutual aid club", "women's relief society", "community service club", "aid for widows circle", "temperance club",
            "moral reform society", "social reform club", "education advocacy society", "literacy club", "feminist discussion circle"
        ] #230 # 2% lf, 15% mf, 60% bf, 75% af
        l_m_hobbies = [
            "walking", "running", "fishing", "hunting small game", "gardening", "vegetable growing", "herb gathering",
            "foraging", "gathering firewood", "bird watching", "animal tracking", "bow making", "arrow making",
            "fletching arrows", "net making", "rope making", "knot tying", "carving wood", "whittling", "stone carving",
            "pottery making", "clay molding", "basket weaving", "rope braiding", "fishing net repair", "boat repair",
            "candle making", "soap making", "bread baking", "cheese making", "butter churning", "milk skimming",
            "meat curing", "smoking meat", "salting meat", "pickling vegetables", "fermenting foods", "food preservation",
            "collecting herbs", "herbal medicine preparation", "flower arranging", "song singing", "playing flute",
            "playing fife", "playing drum", "playing pipes", "dancing", "folk dancing", "singing in chorus",
            "storytelling", "tale telling", "poetry recitation", "letter writing", "keeping a journal", "drawing",
            "sketching", "chalk drawing", "charcoal drawing", "painting on wood", "painting on cloth", "wood burning art",
            "tattooing", "face painting", "body decoration", "whistling tunes", "music improvisation", "music composing",
            "instrument repair", "instrument making", "shoe shining", "boot polishing", "mending clothes", "sewing",
            "patching clothes", "embroidery", "knitting", "crocheting", "loom weaving", "spinning thread",
            "rope braiding", "hat making", "leatherworking", "tool making", "blacksmithing practice", "metalworking",
            "nail making", "small repairs", "lock repairing", "key making", "rope knotting", "leather patching",
            "shoe mending", "boot making", "hat decoration", "millinery", "simple carpentry", "sawing wood",
            "planing wood", "nail making", "furniture repairing", "bench work", "crate making", "box making",
            "chair making", "table making", "wood polishing", "tool sharpening", "stone splitting", "stone polishing",
            "masonry practice", "brick stacking", "clay brick making", "wall building practice", "fence repairing",
            "garden digging", "soil turning", "planting seeds", "watering plants", "weeding garden", "compost making",
            "beekeeping", "bird feeding", "small animal care", "chicken keeping", "duck keeping", "goose keeping",
            "rabbit keeping", "pig tending", "cow milking", "milk gathering", "cheese aging", "egg collecting",
            "egg decorating", "egg hiding games", "collecting shells", "rock collecting", "fossil searching",
            "stone painting", "stick whittling", "bone carving", "horn carving", "clay modeling", "mud brick making",
            "fire tending", "campfire building", "firewood stacking", "sparking flint", "tool cleaning", "knife sharpening",
            "axe sharpening", "hammer polishing", "spade sharpening", "hoe sharpening", "watering garden",
            "gardening for herbs", "herb drying", "herb grinding", "tea blending", "spice mixing", "small cooking",
            "cooking over fire", "roasting meat", "baking bread", "bread shaping", "bun baking", "porridge cooking",
            "stew preparation", "soup preparation", "vegetable peeling", "pot stirring", "wood chopping", "kindling preparation",
            "basket carrying", "bucket carrying", "milk carrying", "water carrying", "firewood gathering", "flower picking",
            "herb picking", "berry gathering", "fruit gathering", "fruit preserving", "jam making", "jelly making",
            "vinegar making", "pickle making", "fermenting cabbage", "fermenting root vegetables", "curdling milk",
            "soap lye making", "candle dipping", "candle rolling", "wax carving", "wax candle painting", "simple quilting",
            "patchwork making", "cloth weaving", "rag weaving", "string braiding", "rope twisting", "knots practice",
            "fishing line making", "hook making", "net weaving", "net repairing", "fish smoking", "fish drying",
            "meat drying", "sausage making", "small boat rowing", "small boat sailing", "swimming", "water crossing",
            "river wading", "lake crossing", "stream hopping", "pond fishing", "frog catching", "tadpole catching",
            "bird calling", "animal calling", "fox calling", "dog training", "hunting small animals", "trapping",
            "trap making", "snare setting", "bird snaring", "fox snaring", "rabbit snaring", "squirrel catching",
            "rat catching", "mouse catching", "cat training", "dog obedience practice", "cockfighting practice",
            "game watching", "animal observing", "star gazing", "moon observation", "weather tracking", "rain tracking",
            "wind tracking", "season tracking", "plant watching", "tree identification", "plant identification",
            "mushroom hunting", "wildflower identification", "bird nesting observation", "egg watching", "insect catching",
            "butterfly collecting", "moth collecting", "beetle collecting", "spider observation", "ant watching",
            "bee watching", "wasp observation", "hornet watching", "dragonfly observation", "butterfly painting",
            "insect sketching", "bird sketching", "animal sketching", "animal sound mimicking", "whistling tunes",
            "song learning", "folk song singing", "dance steps practicing", "improvised dancing", "drum making",
            "flute making", "pipe making", "simple instrument playing", "music practice", "singing solo", "singing in group",
            "storytelling practice", "story memorizing", "poetry recitation", "poetry composing", "letter writing",
            "journal keeping", "small wood carving", "knife carving", "stick carving", "bone carving", "horn shaping",
            "clay figurine making", "mud painting", "chalk drawing", "charcoal sketching", "window decoration", "mud plastering",
            "wall painting", "door decoration", "fence painting", "sign carving", "small furniture making", "bench making",
            "box making", "crate making", "chair making", "table making", "cupboard making", "simple toy making",
            "doll making", "wooden toy carving", "string toy making", "spinning top making", "ball making", "simple game creation",
            "board game making", "dice making", "card making", "score keeping", "coin juggling", "stick juggling",
            "ball tossing", "stone tossing", "throwing practice", "bow practice", "arrow practice", "sword practice",
            "dagger practice", "knife throwing", "spear throwing", "hurling stone", "rock skipping", "tree climbing",
            "rope climbing", "pole vaulting", "leaping practice", "long jump practice", "high jump practice",
            "running races", "relay running", "steeplechase", "obstacle course running", "tug of war", "wrestling",
            "wrestling practice", "sparring", "boxing practice", "fist fighting", "arm wrestling", "wrestling matches",
            "jumping over logs", "river hopping", "wall climbing", "tree swinging", "rope swinging", "rope ladder climbing",
            "canoeing", "rafting", "small raft building", "rafting practice", "camping", "shelter building", "fire building",
            "fire making", "fire tending", "cooking on fire", "smoke signal practice", "signal making", "whistle signaling",
            "drum signaling", "bell ringing", "tool sharpening", "knife sharpening", "axe sharpening", "saw sharpening",
            "chopping wood", "log splitting", "stone splitting", "rock polishing", "flint knapping", "arrowhead making",
            "spearhead making", "bone tool making", "shell tool making", "horn tool making", "animal hide tanning",
            "leather working", "leather sewing", "bag making", "pouch making", "shoe making", "boot mending",
            "hat making", "cap sewing", "belt making", "rope making", "net making", "trap making", "simple hunting tool making",
            "bird trap making", "rabbit trap making", "squirrel trap making", "fishing trap making", "small garden maintenance",
            "weeding", "watering", "harvesting", "storing crops", "drying herbs", "storing seeds", "composting",
            "simple games", "stick fighting", "tag", "hide and seek", "catching games", "throwing games", "stone throwing games",
            "ball games", "rolling hoop games", "jump rope", "rope skipping", "folk games", "card games", "dice games",
            "board games", "puzzle games", "music games", "dance games", "story games", "riddles", "jokes", "mock duels",
            "friendly sparring", "mock battles", "practical jokes", "trick games", "illusion games", "shadow games",
            "fire games", "light games", "moon games", "star games", "animal mimicry", "bird mimicry", "insect mimicry",
            "nature observation", "season tracking", "weather prediction", "cloud watching", "wind pattern observing",
            "rain measurement", "stream measurement", "plant growth measurement", "tree growth observation", "flower bloom timing",
            "folk remedies practice", "herbal remedy testing", "tea making", "herbal infusion making", "simple brewing",
            "mead making", "small batch brewing", "vinegar making", "cider making", "fermentation practice", "cooking experiments",
            "recipe memorization", "recipe improvisation", "spice mixing", "food preservation", "pickling", "smoking foods"
        ] #471 # 10% l, 45% m
        h_m_hobbies = [
            "horse riding", "dressage", "fox hunting", "falconry", "carriage driving", "polo", "hunting on horseback",
            "shooting", "rifle shooting", "pistol shooting", "archery", "fencing", "swordsmanship", "dueling practice",
            "boxing", "military drills", "marksmanship", "hunting expeditions", "stag hunting", "game hunting",
            "bird shooting", "bird hunting", "bird falconry", "angling", "fly fishing", "coarse fishing", "lake fishing",
            "river fishing", "boating", "rowing", "sailing", "yachting", "canoeing", "kayaking", "swimming",
            "skating", "ice skating", "curling", "sledding", "snowshoeing", "skiing", "hiking", "mountaineering",
            "walking tours", "rambling", "gardening", "botany", "flower arranging", "landscaping", "herb gardening",
            "vegetable gardening", "vineyard management", "winemaking", "brewing", "distilling spirits", "tea tasting",
            "coffee tasting", "chocolate tasting", "cooking experiments", "pastry making", "confectionery making",
            "baking bread", "bread shaping", "cake baking", "jam making", "jelly making", "preserving fruits",
            "pickling", "fermenting foods", "culinary tasting", "wine tasting", "ale tasting", "cider tasting",
            "music appreciation", "playing harpsichord", "playing piano", "playing organ", "playing violin", "playing flute",
            "playing harp", "playing lute", "chamber music", "orchestral music", "singing", "choral singing",
            "opera attendance", "composing music", "improvisation", "instrument making", "instrument repair",
            "dancing", "ballroom dancing", "folk dancing", "mask dancing", "minuet practice", "quadrille practice",
            "drawing", "sketching", "watercolor painting", "oil painting", "portrait painting", "landscape painting",
            "still life painting", "miniature painting", "engraving", "etching", "copperplate engraving", "woodcut",
            "sculpting", "marble carving", "stone carving", "bronze casting", "ceramics", "pottery", "porcelain painting",
            "china painting", "tile painting", "mosaic art", "glassblowing", "stained glass", "glass engraving",
            "silversmithing", "goldsmithing", "jewelry making", "watch collecting", "clock making", "clock repair",
            "calligraphy", "penmanship", "letter writing", "poetry writing", "poetry recitation", "literary discussion",
            "reading literature", "book collecting", "manuscript collecting", "library organization", "translation work",
            "philosophy study", "history study", "genealogy research", "travel planning", "foreign language study",
            "map collecting", "cartography", "astronomy", "stargazing", "telescope use", "celestial_body observation",
            "meteorology", "weather tracking", "navigation study", "mechanics study", "engineering study",
            "natural history study", "mineral collecting", "geology", "botany study", "herbarium creation",
            "insect collecting", "butterfly collecting", "entomology", "shell collecting", "marine life observation",
            "animal study", "bird watching", "bird song learning", "falcon training", "hawk training", "dog training",
            "hunting dog breeding", "horse breeding", "equine care", "stable management", "livestock care", "pig breeding",
            "cattle breeding", "sheep breeding", "game animal care", "pet keeping", "dog grooming", "cat grooming",
            "bird breeding", "exotic pet keeping", "miniature gardens", "bonsai", "landscape design", "garden parties",
            "picnics", "theater attendance", "playwriting", "acting", "oratory practice", "debating", "political discussion",
            "philosophical debate", "social hosting", "banquet planning", "feasts organizing", "wine cellaring",
            "art collection", "painting collection", "sculpture collection", "antique collection", "coin collecting",
            "medal collecting", "stamp collecting", "rare books collection", "historical document collection",
            "map collection", "fossil collection", "natural artifact collection", "mineral collection", "shell collection",
            "animal trophy collection", "taxidermy", "hunting trophy mounting", "carriage decoration", "horse harness decorating",
            "musical instrument collection", "instrument tuning", "instrument practice", "private concerts", "singing practice",
            "lyric writing", "poetry reading", "literary salon attendance", "scientific experiment", "chemistry study",
            "alchemy", "laboratory practice", "medicine study", "anatomy study", "dissection study", "pharmacy practice",
            "herbal medicine", "horticulture study", "vine cultivation", "wine blending", "distilling practice", "liquor tasting",
            "tea ceremony practice", "coffee brewing", "chocolate preparation", "cooking competition", "pastry decoration",
            "cake decorating", "sugar craft", "table setting", "fine dining etiquette", "hosting social events",
            "ball organization", "mask ball preparation", "theater production", "costume design", "stage design",
            "lighting study", "acoustics study", "debate club", "philosophical club", "literary club", "music club",
            "gardening club", "botany club", "hunting club", "fishing club", "sailing club", "rowing club",
            "equestrian club", "fencing club", "shooting club", "archery club", "boxing club", "military drill club",
            "painting club", "drawing club", "sculpture club", "ceramics club", "porcelain club", "glasswork club",
            "calligraphy club", "letter writing club", "poetry club", "literary salon", "philosophy society",
            "astronomy society", "natural history society", "mechanics society", "navigation society", "geography club",
            "mineralogy club", "botanical society", "entomology club", "birdwatching club", "falconry club",
            "dog breeding club", "horse breeding club", "wine tasting club", "beer tasting club", "tea club",
            "coffee club", "chocolate club", "music appreciation society", "opera society", "chamber music society",
            "orchestral society", "ballroom dancing", "folk dancing", "mask dancing", "minuet practice", "quadrille practice",
            "literary discussion group", "poetry reading circle", "book club", "philosophical discussion group",
            "political debate group", "social reform society", "charity organizing", "volunteer coordination",
            "patronage of artists", "commissioning artworks", "collecting curiosities", "cabinet of curiosities",
            "travel for leisure", "foreign travel", "cultural study trips", "art appreciation trips", "museum visits",
            "castle touring", "garden touring", "estate touring", "antique furniture study", "furniture restoration",
            "jewelry collecting", "gemstone study", "silverware collecting", "china collecting", "porcelain collecting",
            "watch collecting", "clock collecting", "horology study", "alchemy practice", "scientific experiments",
            "chemistry experiments", "physics experiments", "mechanics experiments", "astronomical observations",
            "weather recording", "gardening experiments", "horticulture experiments", "breeding experiments",
            "animal behavior observation", "bird song study", "falconry experiments", "dog training experiments",
            "horse training experiments", "music composition", "lyric composition", "instrument crafting", "instrument tuning",
            "private concerts", "musical salons", "opera attendance", "theater attendance", "poetry recitals",
            "storytelling", "oratory practice", "public speaking", "debating society", "philosophical club meetings",
            "literary salons", "hosting salons", "hosting banquets", "hosting balls", "hosting gatherings", "entertaining guests",
            "fine dining practices", "etiquette practice", "table manners", "wine service", "tea service", "coffee service",
            "sugar artistry", "candle making", "decorative arts", "painting on walls", "decorating rooms", "interior design",
            "furniture arranging", "gardening design", "landscape design", "flower arranging", "miniature gardens",
            "bonsai practice", "exotic plant cultivation", "greenhouse care", "tropical plant care", "exotic animal keeping",
            "rare bird keeping", "exotic pet keeping", "taxidermy collection", "hunting trophies", "animal study",
            "bird observation", "bird watching", "botany observation", "plant cataloging", "map making", "cartography study",
            "navigation practice", "astronomical navigation", "celestial observation", "star charting", "moon observation",
            "celestial_body observation", "telescope making", "telescope usage", "observatory visits", "scientific correspondence",
            "letter writing on science", "philosophy writing", "literary composition", "poetry composition", "story writing",
            "essay writing", "publishing letters", "printing practice", "book production", "printing press observation",
            "paper making", "ink making", "engraving practice", "etching practice", "woodcutting", "copperplate engraving",
            "portrait painting", "landscape painting", "still life painting", "miniature painting", "sculpture carving",
            "marble carving", "stone carving", "bronze casting", "ceramics", "pottery", "porcelain painting", "china painting",
            "tile painting", "mosaic making", "glassblowing", "stained glass making", "glass engraving", "silversmithing",
            "goldsmithing", "jewelry making", "watch repair", "clock repair"
        ] #457 # 80% b, 95% a
        l_f_hobbies = [
            "sewing", "mending clothes", "patching garments", "knitting", "crocheting", "embroidery", "needlework",
            "quilting", "rag weaving", "spinning thread", "loom weaving", "cloth dyeing", "cloth painting", "cloth decorating",
            "basket weaving", "rope braiding", "rope making", "cord making", "flower arranging", "herb gathering",
            "herbal medicine preparation", "gardening", "vegetable gardening", "flower gardening", "herb gardening",
            "berry picking", "fruit picking", "foraging", "firewood gathering", "water carrying", "milk gathering",
            "butter churning", "cheese making", "bread baking", "bun baking", "pastry making", "jam making", "jelly making",
            "pickling vegetables", "fermenting foods", "cooking simple meals", "stew preparation", "soup preparation",
            "pancake making", "pottage making", "candle making", "soap making", "cleaning", "laundry", "clothes drying",
            "ironing", "clothes folding", "scrubbing floors", "dusting", "window cleaning", "sweeping", "mopping",
            "organizing household", "childcare", "baby care", "feeding children", "teaching children letters", "teaching children numbers",
            "storytelling", "song singing", "folk singing", "dancing", "folk dancing", "hand clapping games", "singing games",
            "musical instrument playing", "flute playing", "pipe playing", "drum playing", "humming tunes", "whistling",
            "poetry recitation", "poetry composing", "letter writing", "journal keeping", "diary keeping", "drawing", "sketching",
            "chalk drawing", "charcoal sketching", "painting", "watercolor painting", "oil painting on small surfaces",
            "miniature painting", "face painting", "decorative art", "wall decoration", "small sculpture", "clay modeling",
            "pottery making", "ceramics", "mosaic making", "tile painting", "simple weaving", "basket decoration", "hat making",
            "cap sewing", "cloth folding", "button making", "lace making", "ribbon braiding", "ribbon sewing", "bow making",
            "hair braiding", "hair decorating", "simple jewelry making", "bead stringing", "beadwork", "button embroidery",
            "spinning wool", "spinning flax", "wool dyeing", "cloth sewing", "applique", "patchwork", "simple quilting",
            "pillow making", "curtain sewing", "towel embroidery", "cloth painting", "cloth stenciling", "cloth printing",
            "paper making", "bookbinding", "letter copying", "calligraphy", "paper folding", "paper cutting", "papercraft",
            "miniature bookmaking", "flower pressing", "leaf pressing", "herb pressing", "herb drying", "tea blending",
            "herbal infusion making", "spice mixing", "simple brewing", "small batch brewing", "mead making", "cider making",
            "vinegar making", "fermentation experiments", "kitchen experiments", "cooking improvisation", "recipe memorization",
            "food preservation", "smoking meat", "drying herbs", "storing seeds", "plant propagation", "seed sorting",
            "gardening experiments", "composting", "plant observation", "flower sketching", "plant sketching", "herb illustration",
            "tree watching", "season tracking", "weather observation", "moon watching", "star watching", "insect catching",
            "butterfly catching", "moth catching", "beetle catching", "spider observation", "ant watching", "bee watching",
            "bird watching", "nest observation", "egg watching", "small animal tracking", "frog catching", "tadpole catching",
            "river wading", "stream hopping", "small boat rowing", "swimming practice", "ice skating", "sledding", "snowshoe walking",
            "walking tours", "rambling", "nature observation", "animal sound mimicking", "folk remedy preparation",
            "herbal salve making", "herbal ointment making", "simple dyeing", "yarn dyeing", "wool blending", "thread spinning",
            "cloth wrapping", "wrapping gifts", "card making", "small toy making", "doll making", "stuffed animal making",
            "wood carving", "stick whittling", "bone carving", "horn carving", "shell decorating", "stone painting",
            "stone stacking", "rock collecting", "shell collecting", "flower collecting", "fruit preserving", "egg decorating",
            "egg hiding games", "rope jumping", "stick games", "ball tossing", "stone tossing", "ball rolling", "stone skipping",
            "tag games", "hide and seek", "catching games", "friendship games", "jumping practice", "leaping practice",
            "tug of war", "wrestling games", "mock duels", "friendly sparring", "mock battles", "dance practice", "singing practice",
            "story memorizing", "riddle solving", "poem memorizing", "folk tale learning", "letter reading", "book reading",
            "story reading", "fable reading", "fairy tale telling", "song learning", "song composing", "folk music learning",
            "instrument tuning", "instrument repair", "small instrument crafting", "flute crafting", "pipe crafting",
            "drum crafting", "singing in groups", "solo singing", "song improvisation", "rhythm practice", "clapping games",
            "hand games", "finger games", "rope games", "stick games", "stone games", "ball games", "jump rope", "skipping rope",
            "exercise routines", "stretching", "yoga-like poses", "breathing exercises", "meditation", "quiet reflection",
            "prayer", "morning rituals", "evening rituals", "letter copying", "calligraphy practice", "poem writing", "song writing",
            "story composing", "journal keeping", "diary illustration", "drawing scenes", "drawing animals", "drawing plants",
            "sketching humans", "sketching daily life", "observational drawing", "nature sketching", "small sculpture making",
            "clay figurines", "mud brick making", "mud plastering", "wall decoration", "simple mural making", "chalk wall drawings",
            "charcoal sketching", "painting small surfaces", "painting wood objects", "painting ceramics", "painting pottery",
            "pottery shaping", "pottery glazing", "pottery painting", "decorating household items", "decorating clothes",
            "cloth embellishing", "ribbon work", "bow making", "button decoration", "lace embroidery", "small quilt making",
            "pillow embroidery", "cloth stenciling", "paper folding", "paper cutting", "paper decoration", "letter decoration",
            "book embellishment", "book binding", "book restoration", "miniature book making", "flower pressing", "leaf pressing",
            "herb pressing", "herb drying", "tea blending", "herbal infusion", "spice mixing", "simple brewing", "small batch brewing",
            "mead making", "cider making", "vinegar making", "fermentation", "cooking improvisation", "recipe testing", "food preservation",
            "smoking meat", "drying herbs", "storing seeds", "plant propagation", "seed sorting", "gardening experiments", "composting",
            "plant observation", "flower sketching", "plant sketching", "herb illustration", "tree watching", "season tracking",
            "weather observation", "moon watching", "star watching", "insect catching", "butterfly catching", "moth catching",
            "beetle catching", "spider observation", "ant watching", "bee watching", "bird watching", "nest observation",
            "egg watching", "small animal tracking", "frog catching", "tadpole catching", "river wading", "stream hopping",
            "small boat rowing", "swimming practice", "ice skating", "sledding", "snowshoe walking", "walking tours", "rambling"
        ] #378 # 20% lf, 60% mf
        h_f_hobbies = [
            "oil painting", "watercolor painting", "miniature painting", "portrait painting", "landscape painting",
            "still life painting", "flower painting", "decorative painting", "calligraphy", "illuminated manuscript design",
            "letter writing", "poetry composition", "poetry recitation", "story writing", "literary salons",
            "reading classic literature", "translation of texts", "foreign language study", "philosophy study",
            "history study", "genealogy research", "book collecting", "manuscript collecting", "library organization",
            "music playing", "harpsichord playing", "piano playing", "organ playing", "violin playing", "harp playing",
            "lute playing", "chamber music", "orchestral music appreciation", "opera attendance", "singing", "choral singing",
            "lyric composition", "song composition", "instrument tuning", "private concerts", "musical salons",
            "dancing elegantly", "ballroom dancing", "minuet practice", "quadrille practice", "mask ball participation",
            "drawing refined sketches", "chalk drawing", "charcoal sketching", "miniature sketching", "sculpting marble",
            "clay modeling for decoration", "ceramics painting", "pottery for decoration", "porcelain painting",
            "china painting", "tile painting", "mosaic design", "stained glass design", "glass engraving design",
            "silversmithing design", "goldsmithing design", "jewelry design", "watch collecting", "clock collecting",
            "clock design", "lace making", "fine embroidery", "needlework art", "needlepoint", "quilting decorative",
            "applique", "tapestry design", "decorative pillows", "curtain embroidery", "dress design", "millinery",
            "hat decoration", "hair ornament crafting", "perfume creation", "scented sachet making", "soap making",
            "candle making for decoration", "flower arranging", "bonsai cultivation", "miniature gardens", "garden design",
            "horticulture study", "greenhouse management", "exotic plant cultivation", "vineyard management", "winemaking for leisure",
            "wine blending and tasting", "tea tasting", "coffee tasting", "chocolate tasting", "confectionery making",
            "pastry decoration", "cake decorating", "table setting design", "hosting social events", "banquet planning",
            "feast organizing", "hosting balls", "hosting salons", "social hosting", "entertaining distinguished guests",
            "fine dining etiquette practice", "tea ceremony practice", "tabletop decoration", "decorative arts",
            "interior design", "furniture arrangement", "room decoration", "wall painting", "miniature room decoration",
            "cabinet of curiosities curation", "art collection", "painting collection", "sculpture collection",
            "antique collection", "coin collection", "medal collection", "stamp collection", "rare book collection",
            "historical document collection", "map collection", "fossil collection", "mineral collection", "shell collection",
            "natural artifact collection", "taxidermy display", "ornamental animal keeping", "bird song study",
            "falconry observation", "dog training observation", "horsemanship observation", "astronomy", "stargazing",
            "telescope use", "celestial_body observation", "moon observation", "celestial charting", "meteorology", "weather recording",
            "navigation study", "mechanics study", "engineering observation", "scientific experiments observation",
            "alchemy study", "chemistry study", "physics study", "natural history observation", "mineralogy study",
            "geology study", "botany study", "herbarium creation", "entomology study", "insect sketching", "butterfly collecting",
            "marine life illustration", "bird observation", "bird sketching", "animal study observation", "plant observation",
            "flower sketching", "plant sketching", "herb illustration", "tree observation", "season tracking",
            "moon observation journaling", "star charting", "celestial drawing", "small boat leisure rowing", "swimming elegantly",
            "walking tours of estates", "rambling through gardens", "hiking picturesque landscapes", "mountaineering for leisure",
            "equitation", "refined horseback riding", "shooting sport as leisure", "rifle target shooting", "archery for sport",
            "fencing lessons", "dueling lessons observation", "ballroom music study", "song improvisation", "instrument crafting observation",
            "private concert hosting", "music salon participation", "opera singing", "theater attendance", "poetry recitals",
            "story recitals", "oratory practice", "public speaking", "debating society", "philosophical club", "literary discussion",
            "hosting salons", "hosting banquets", "hosting balls", "entertaining guests", "charity organizing",
            "volunteer coordination", "patronage of artists", "commissioning artworks", "cabinet of curiosities arrangement",
            "travel for leisure", "foreign cultural trips", "museum visits", "castle touring", "garden touring", "estate touring",
            "art appreciation trips", "antique furniture study", "furniture restoration observation", "jewelry collecting",
            "gemstone study", "silverware collecting", "china collecting", "porcelain collecting", "watch collecting", "clock collecting",
            "horology study", "scientific correspondence", "letter writing on science", "literature composition", "essay writing",
            "publishing letters", "printing observation", "book production oversight", "engraving observation", "etching observation",
            "woodcut observation", "copperplate engraving observation", "portrait painting observation", "landscape painting observation",
            "still life painting observation", "miniature painting observation", "sculpture observation", "marble carving observation",
            "bronze casting observation", "ceramics decoration observation", "pottery decoration observation", "porcelain painting observation",
            "china painting observation", "tile painting observation", "mosaic design observation", "glass engraving design observation",
            "silversmithing design observation", "goldsmithing design observation", "jewelry design observation", "watch repair observation",
            "clock repair observation", "hosting refined social games", "poetry reading circles", "literary study groups",
            "philosophy reading circles", "debate preparation", "oratory study", "music composition observation", "lyric composition observation"
        ] #264 # 90% bf, 99% af
        sleeping_habits = [
            "going to bed early", "going to bed late", "sleeping in", "taking naps", "oversleeping",
            "under sleeping", "sleeping with lights on", "sleeping with lights off", "sleeping with a nightlight",
            "sleeping with a fan", "sleeping with white noise", "sleeping with music", "sleeping with TV on",
            "sleeping with curtains open", "sleeping with curtains closed", "sleeping on back", "sleeping on stomach",
            "sleeping on side", "sleeping curled up", "sleeping stretched out", "sleeping with multiple pillows",
            "sleeping with no pillow", "sleeping with a body pillow", "sleeping with weighted blanket",
            "sleeping in a hammock", "sleeping on the floor", "sleeping on a futon", "sleeping on a sofa",
            "sleeping on a soft mattress", "sleeping on a firm mattress", "sleeping with multiple blankets",
            "sleeping with only a sheet", "sleeping in a cool room", "sleeping in a warm room",
            "sleeping with socks on", "sleeping with socks off", "sleeping with shoes on", "sleeping without shoes",
            "sleeping with pet in bed", "sleeping with pet nearby", "sleeping alone", "sleeping with partner",
            "sleeping with children nearby", "sleeping with multiple people", "sleeping in a quiet room",
            "sleeping in a noisy room", "sleeping during the day", "sleeping at night", "sleeping in short intervals",
            "sleeping in long intervals", "sleeping in shifts", "sleeping deeply", "sleeping lightly",
            "frequent awakenings", "waking up in middle of night", "waking up early", "waking up late",
            "sleeping after exercise", "sleeping after meals", "sleeping after drinking caffeine", "sleeping after alcohol",
            "sleeping after meditation", "sleeping after reading", "sleeping with blanket over head", "sleeping with pillow over head",
            "sleeping in silence", "sleeping with background noise", "sleeping with fan noise", "sleeping with air conditioner",
            "sleeping with heater on", "sleeping in humid room", "sleeping in dry room", "sleeping in dark room",
            "sleeping in bright room", "sleeping in warm bed", "sleeping in cold bed", "sleeping with alarm set",
            "sleeping without alarm", "sleeping in comfortable clothes", "sleeping in tight clothes", "sleeping in pajamas",
            "sleeping in nightshirt", "sleeping naked", "sleeping with blanket tucked in", "sleeping with blanket loose",
            "sleeping with body aligned", "sleeping with body twisted", "sleeping with arms above head", "sleeping with arms at side",
            "sleeping with hands under pillow", "sleeping with hands on chest", "sleeping with legs crossed", "sleeping with legs straight",
            "sleeping on soft pillows", "sleeping on hard pillows", "sleeping with pillow under knees", "sleeping with pillow between knees",
            "sleeping in cool bed", "sleeping in warm bed", "sleeping with eye mask", "sleeping with ear plugs",
            "sleeping with fan pointed at face", "sleeping with fan pointed away", "sleeping with blankets tight", "sleeping with blankets loose",
            "sleeping on left side", "sleeping on right side", "sleeping on stomach curled", "sleeping on stomach stretched",
            "sleeping in fetal position", "sleeping with head elevated", "sleeping flat", "sleeping with head tilted",
            "sleeping with neck supported", "sleeping with neck unsupported", "sleeping in quiet environment", "sleeping in crowded environment",
            "sleeping in new place", "sleeping in familiar place", "sleeping on weekends", "sleeping on weekdays",
            "sleeping with partner snoring", "sleeping with partner silent", "sleeping with children awake", "sleeping with children asleep",
            "sleeping with music in background", "sleeping with TV in background", "sleeping after reading", "sleeping after studying",
            "sleeping after work", "sleeping after leisure", "sleeping in late evening", "sleeping in early evening",
            "sleeping after heavy meal", "sleeping after light meal", "sleeping after snacks", "sleeping after tea",
            "sleeping after coffee", "sleeping after alcohol", "sleeping with pillow hugging", "sleeping with pillow between arms",
            "sleeping with blanket over face", "sleeping with blanket under body", "sleeping with hands covering face", "sleeping with hands on stomach",
            "sleeping with soft mattress", "sleeping with firm mattress", "sleeping on bed", "sleeping on floor mat",
            "sleeping in hammock", "sleeping in tent", "sleeping in couch", "sleeping in armchair",
            "sleeping in recliner", "sleeping in car", "sleeping in train", "sleeping in plane",
            "sleeping on long trips", "sleeping in short naps", "sleeping intermittently", "sleeping continuously",
            "sleeping with pets under blanket", "sleeping with pets beside bed", "sleeping alone in room", "sleeping with other people in room",
            "sleeping after exercise", "sleeping before exercise", "sleeping after meditation", "sleeping before meditation",
            "sleeping in cold room", "sleeping in warm room", "sleeping with fan on", "sleeping with heater on",
            "sleeping with soft pillow", "sleeping with hard pillow", "sleeping in dark", "sleeping with some light",
            "sleeping with white noise", "sleeping with music playing", "sleeping with alarm set", "sleeping without alarm",
            "sleeping in new bed", "sleeping in old bed", "sleeping with stuffed animal", "sleeping without stuffed animal",
            "sleeping with blanket tucked in", "sleeping with blanket loose", "sleeping in fetal position", "sleeping stretched out",
            "sleeping on back", "sleeping on side", "sleeping on stomach", "sleeping curled up", "sleeping with arms above head",
            "sleeping with arms by side", "sleeping with hands under pillow", "sleeping with hands on chest", "sleeping with head elevated",
            "sleeping flat", "sleeping with pillow between legs", "sleeping with pillow under knees", "sleeping on left side", "sleeping on right side"
        ] #203
        av_sleeping_hours=[
            "1.5","2", "3", "4", "5", "6"
        ] #6
        friend_habits_f = [
            "hosting tea parties", "attending tea parties", "writing letters", "exchanging letters", "sending postcards",
            "reading aloud together", "sharing books", "discussing literature", "sharing poetry", "reciting poetry",
            "attending temple together", "visiting the sick", "charity work together", "volunteering at orphanages",
            "attending social gatherings", "dancing together", "attending balls", "going to markets together",
            "gossiping", "sharing news", "sewing together", "knitting together", "embroidering together",
            "quilting together", "crochet circles", "lace making circles", "flower arranging together", "gardening together",
            "herbal preparation together", "cooking together", "baking together", "jam making together", "wine tasting together",
            "attending musical gatherings", "playing instruments together", "singing together", "choir practice together",
            "harpsichord practice together", "piano practice together", "folk singing", "dancing lessons together",
            "attending lectures together", "participating in debates", "philosophy discussions", "reading societies",
            "attending charity meetings", "planning charity events", "fundraising together", "organizing social events",
            "letter writing clubs", "poetry clubs", "literary clubs", "reading circles", "storytelling circles",
            "attending plays", "performing plays", "acting together", "dramatic readings", "attending puppet shows",
            "attending markets together", "shopping together", "embroidery guild meetings", "sewing circles", "crafting together",
            "attending fairs", "attending festivals", "walking together", "picnics", "nature walks",
            "observing plants", "observing flowers", "observing herbs", "bird watching", "collecting botanical samples",
            "attending social calls", "visiting neighbors", "hosting neighbors", "receiving guests", "entertaining at home",
            "attending social clubs", "charitable societies", "mutual aid societies", "visiting the poor", "aiding widows",
            "advising friends", "sharing recipes", "sharing skills", "teaching younger friends", "mentoring",
            "learning crafts together", "practicing calligraphy", "writing practice", "handwriting exchange", "exchanging journals",
            "attending religious studies", "discussing sermons", "praying together", "attending mass", "attending convent readings",
            "attending musical performances", "attending concerts", "attending operas", "attending recitals", "participating in recitals",
            "attending balls", "dancing instruction", "learning etiquette together", "sharing fashion advice", "helping with wardrobe",
            "visiting estates", "attending gardens of estates", "touring manors", "sketching together", "drawing together",
            "painting together", "watercolor painting", "portrait painting", "sharing art techniques", "attending art exhibitions",
            "attending salons", "hosting salons", "discussing philosophy", "discussing literature", "discussing politics",
            "attending social debates", "discussing social issues", "planning community events", "organizing meetings", "attending lectures",
            "sharing music sheets", "sharing poems", "performing music together", "singing duets", "playing chamber music",
            "attending book clubs", "organizing reading sessions", "writing critiques", "sharing critiques", "exchanging opinions",
            "gardening lessons", "teaching crafts", "sharing household tips", "preparing food together", "attending baking classes",
            "wine making lessons", "cheese making lessons", "knitting lessons", "sewing lessons", "quilting lessons",
            "hosting small gatherings", "attending small gatherings", "inviting friends for tea", "receiving friends for tea",
            "attending discussion circles", "sharing knowledge", "storytelling circles", "sharing local news", "attending poetry readings",
            "visiting libraries together", "reading together", "attending archives", "sharing historical knowledge", "discussing fashion trends",
            "attending fairs together", "visiting markets", "helping with errands", "accompanying on errands", "visiting other homes",
            "attending lectures together", "sharing medical knowledge", "learning herbs together", "practicing medicine discussion", "sharing remedies",
            "attending health advice circles", "discussing remedies", "attending musical circles", "sharing instrument practice", "attending salons",
            "hosting salons", "attending political discussions", "discussing civic matters", "charity project planning", "fundraising planning",
            "walking in gardens", "walking in town", "attending promenades", "attending carriage rides", "attending seaside trips",
            "sharing clothing patterns", "sharing embroidery patterns", "sharing knitting patterns", "attending stitching circles", "attending quilting circles",
            "writing poems together", "reciting poems together", "sharing letters of interest", "sharing personal experiences", "visiting sick friends",
            "attending funeral processions together", "hosting memorial gatherings", "preparing events together", "discussing moral topics", "discussing social norms",
            "sharing household advice", "helping each other with chores", "sharing childcare advice", "teaching children together", "attending children's events",
            "hosting charity teas", "participating in charity fairs", "assisting in religious charity", "sharing prayers", "attending spiritual discussions",
            "organizing literary competitions", "attending storytelling contests", "hosting poetry readings", "writing letters to noble friends", "sharing noble etiquette",
            "learning dance together", "practicing dance steps", "attending dance lessons", "attending musical entertainment", "performing in plays",
            "attending public readings", "visiting estates for inspiration", "sketching estate gardens", "drawing portraits of friends", "painting landscapes together",
            "sharing artistic materials", "sharing sewing materials", "sharing craft materials", "attending charity bazaars", "hosting charity bazaars",
            "sharing home remedies", "learning home remedies", "attending etiquette lessons", "teaching etiquette", "learning social graces",
            "discussing morals", "sharing life advice", "mentoring younger women", "assisting with education", "sharing literacy skills",
            "attending sewing circles", "teaching needlework", "learning embroidery", "attending quilting bees", "participating in quilting bees",
            "hosting reading groups", "attending book discussions", "sharing poetry collections", "discussing plays", "sharing music pieces",
            "attending musical performances", "learning to play instruments together", "singing duets", "playing chamber music", "visiting botanical gardens",
            "learning about plants", "collecting botanical specimens", "sharing gardening techniques", "attending nature walks", "discussing flora and fauna",
            "sharing personal news", "gossiping lightly", "sharing opinions", "visiting friends' homes", "receiving friends at home",
            "sharing household tips", "helping with domestic tasks", "learning domestic skills together", "sharing fashion advice", "learning fashion trends together"
        ] #273
        friend_habits_m = [
            "attending taverns together", "drinking ale", "drinking wine", "sharing cigars", "playing cards",
            "gambling", "chess matches", "backgammon games", "attending political discussions", "debating politics",
            "attending town meetings", "discussing business ventures", "trading news", "exchanging letters", "writing letters",
            "reading newspapers together", "attending lectures", "joining literary circles", "discussing literature", "sharing poetry",
            "writing poetry together", "visiting coffee houses", "attending social clubs", "hosting social gatherings", "attending balls",
            "dancing instruction", "organizing hunting trips", "fox hunting together", "stag hunting", "bird hunting",
            "fishing trips", "angling together", "attending archery practice", "participating in duels", "swordsmanship practice",
            "fencing practice", "horseback riding together", "attending military drills", "practicing marksmanship", "gun practice",
            "rifle practice", "pistol shooting", "bow practice", "hunting dogs training", "greyhound racing",
            "attending cockfights", "participating in bear baiting", "organizing animal baiting", "attending fairs", "participating in festivals",
            "traveling together", "exploration trips", "attending art exhibitions", "sketching together", "drawing landscapes",
            "portrait painting", "attending music performances", "playing instruments", "singing together", "choir practice",
            "attending theater performances", "acting together", "storytelling circles", "reading aloud", "literacy circles",
            "hosting salons", "attending salons", "attending scientific discussions", "discussing astronomy", "discussing natural history",
            "botany studies", "gardening discussions", "herbalism study", "animal studies", "observing wildlife",
            "attending lectures on science", "participating in experiments", "practicing navigation", "cartography discussions", "map making",
            "attending navigation lessons", "shipbuilding discussions", "attending workshops", "metalworking workshops", "blacksmithing practice",
            "sword making", "armor making", "attending clock making lessons", "watch making practice", "instrument crafting",
            "attending social debates", "discussing philosophy", "debating ethics", "debating religion", "visiting estates",
            "touring manors", "observing architecture", "sketching estates", "attending balls", "dancing practice",
            "hosting social gatherings", "attending musical rehearsals", "attending poetry readings", "sharing literary works", "exchanging news",
            "writing critiques", "reading critiques together", "attending book clubs", "attending reading societies", "mentoring younger men",
            "teaching skills", "learning crafts together", "attending craft guilds", "sharing trade secrets", "attending trade meetings",
            "organizing competitions", "attending athletic competitions", "boxing matches", "wrestling matches", "archery contests",
            "fencing contests", "horse racing", "polo games", "jousting practice", "target shooting",
            "bowling competitions", "lawn games", "skittles matches", "playing lawn bowls", "croquet games",
            "attending military exercises", "training together", "practicing formations", "attending drills", "attending parades",
            "organizing charity work", "attending charity events", "fundraising together", "building community projects", "assisting the poor",
            "visiting prisons", "attending court sessions", "discussing law", "mentoring apprentices", "sharing career advice",
            "trading goods", "bartering", "attending markets", "shopping together", "discussing business ventures",
            "writing journals", "exchanging journals", "sharing experiences", "hosting reading circles", "attending story readings",
            "visiting libraries", "attending archives", "studying historical texts", "attending scientific societies", "attending philosophy clubs",
            "sharing inventions", "attending engineering discussions", "organizing workshops", "building models together", "experimenting with mechanics",
            "attending social walks", "walking together", "attending promenades", "horseback excursions", "carriage rides together",
            "traveling to countryside", "attending feasts", "hosting feasts", "attending banquets", "discussing agriculture",
            "gardening discussions", "horticulture clubs", "observing plants", "attending flower shows", "sharing plant specimens",
            "attending wine tastings", "brewing discussions", "distilling practices", "attending cooking demonstrations", "sharing culinary tips",
            "sharing recipes", "attending cultural events", "attending musical soirées", "playing chamber music", "singing duets",
            "practicing instruments", "attending opera performances", "attending theater rehearsals", "performing together", "attending puppet shows",
            "discussing philosophy", "debating morality", "attending debate societies", "sharing political ideas", "attending civic meetings",
            "attending lecture series", "hosting reading salons", "attending literary salons", "discussing poetry", "reading literary works",
            "sharing travel experiences", "visiting friends’ estates", "hunting trips", "fishing trips", "bird watching excursions",
            "studying animals", "observing nature", "sketching animals", "drawing landscapes", "attending botanical gardens",
            "attending art workshops", "learning painting techniques", "learning sketching techniques", "attending sculpture classes", "sharing techniques",
            "hosting social games", "attending card games", "attending dice games", "sharing game strategies", "attending billiards matches",
            "attending snooker matches", "organizing competitions", "attending athletic practices", "attending boxing clubs", "attending wrestling clubs",
            "attending fencing clubs", "archery practice", "attending rifle clubs", "pistol clubs", "attending crossbow practice",
            "sharing hunting knowledge", "training hunting dogs", "training falcons", "attending animal care discussions", "mentoring younger men",
            "teaching trades", "sharing trade knowledge", "participating in apprenticeships", "learning new skills", "sharing inventions",
            "experimenting together", "sharing knowledge", "attending science lectures", "attending anatomy lessons", "attending navigation lessons",
            "studying astronomy", "observing stars", "attending shipbuilding workshops", "attending carpentry lessons", "sharing construction techniques",
            "attending metalwork lessons", "attending blacksmithing workshops", "attending clock making lessons", "attending watch making workshops",
            "crafting instruments", "sharing mechanical knowledge", "attending engraving classes", "attending etching workshops", "attending painting lessons",
            "attending drawing lessons", "sketching together", "painting portraits together", "attending music practice sessions", "singing in ensembles",
            "playing chamber music", "performing duets", "organizing social events", "attending social events", "discussing news",
            "sharing letters", "writing letters together", "reading aloud", "storytelling", "visiting public lectures",
            "attending fairs", "attending festivals", "hosting small gatherings", "attending small gatherings", "organizing charitable events",
            "fundraising together", "attending markets", "shopping together", "traveling together", "attending hunting trips"
        ] #289
        friend_habits_m_kid = [
            "playing marbles", "playing stickball", "playing tag", "hide and seek", "playing with hoops",
            "rolling hoops", "playing with wooden swords", "playing pretend knights", "mock duels", "playing with toy horses",
            "wooden horse riding", "playing with toy soldiers", "building forts", "tree climbing", "playing in streams",
            "skipping stones", "fishing in streams", "hunting small animals", "bird watching", "collecting insects",
            "collecting shells", "collecting feathers", "drawing with chalk", "sketching on paper", "writing stories",
            "practicing letters", "learning poetry", "reciting poems", "storytelling", "playing drums",
            "singing songs", "playing flutes", "learning music", "attending lessons together", "helping each other study",
            "learning arithmetic", "practicing counting", "learning Latin", "reciting Latin", "learning religion",
            "attending catechism", "praying together", "going to temple", "walking to school", "attending school together",
            "reading together", "writing letters to each other", "exchanging notes", "pranking each other", "playing harmless tricks",
            "mock sword fights", "playing with slingshots", "shooting with bows", "playing archery targets", "attending small races",
            "running races", "jumping contests", "climbing competitions", "playing ball games", "rolling balls",
            "throwing sticks", "catching sticks", "tug of war", "wrestling", "shadow boxing",
            "learning fencing", "practicing fencing stances", "riding horses together", "playing tag on horseback", "mock jousting",
            "building small carts", "racing carts", "pushing wheelbarrows", "playing with toy boats", "floating boats in streams",
            "skating on frozen ponds", "sledding in winter", "sliding on ice", "playing snowball fights", "making snow forts",
            "playing in gardens", "chasing animals", "helping with chores", "running errands together", "delivering messages",
            "visiting neighbors", "gathering firewood", "feeding animals", "milking cows", "collecting eggs",
            "playing with dogs", "playing with cats", "caring for pets", "exploring forests", "finding hidden paths",
            "climbing trees", "hiding in bushes", "building tree forts", "learning knots", "tying ropes",
            "learning basic carpentry", "hammering small nails", "carving wood", "whittling sticks", "building toys",
            "making slingshots", "throwing stones", "chasing each other", "racing down hills", "jumping streams",
            "wading in rivers", "fishing with lines", "attending village fairs", "playing games at fairs", "competing in small contests",
            "watching traveling performers", "playing with puppets", "mocking adults playfully", "imitating adults", "learning trades",
            "watching blacksmiths", "watching carpenters", "watching weavers", "mimicking trades", "learning hunting",
            "tracking animals", "setting traps", "practicing aim", "pretend hunting", "learning fishing techniques",
            "learning boating skills", "rowing small boats", "floating leaf boats", "learning navigation", "exploring streams",
            "visiting markets", "observing merchants", "imitating sellers", "playing pretend shop", "trading small items",
            "sharing snacks", "sharing toys", "swapping small gifts", "exchanging carved toys", "exchanging carved animals",
            "telling jokes", "telling riddles", "telling ghost stories", "telling folk tales", "acting out stories",
            "mimicking animals", "pretending to be soldiers", "pretending to be kings", "pretending to be explorers", "pretending to be sailors",
            "learning to whistle", "playing with whistles", "playing drums together", "making noise", "creating simple games",
            "drawing maps", "creating treasure hunts", "hiding small items", "finding hidden items", "playing tag with sticks",
            "running races with sticks", "mock battles", "toy battles", "pretend naval battles", "pretend army battles",
            "learning to throw stones accurately", "throwing small balls", "playing catch", "learning to jump far", "jumping over obstacles",
            "practicing balance", "walking on beams", "balancing on logs", "walking along fences", "climbing fences",
            "collecting rocks", "collecting minerals", "making collections", "displaying collections", "telling stories about collections",
            "learning rhymes", "reciting rhymes", "singing rhymes", "sharing rhymes", "writing rhymes",
            "drawing animals", "drawing landscapes", "drawing houses", "drawing people", "sharing drawings",
            "making small wooden toys", "carving animals", "carving sticks", "making miniature tools", "pretend blacksmithing",
            "playing hide and seek in groups", "playing tag in groups", "creating obstacle courses", "racing obstacle courses", "jumping over streams",
            "sledding races", "skating races", "throwing snowballs", "building small snow structures", "playing pretend games",
            "acting scenes together", "learning storytelling skills", "performing small plays", "creating small shows", "entertaining friends",
            "sharing snacks during games", "sharing drinks", "swapping small gifts", "making small charms", "collecting small treasures",
            "pretending to be adults", "mocking adults playfully", "role-playing adults", "playing mock officials", "mock judges",
            "pretend school lessons", "learning small lessons together", "reading short texts together", "writing short notes", "sending messages",
            "messing with small pets", "feeding small animals", "learning responsibility", "caring for younger siblings together", "helping with chores",
            "playing on hills", "rolling down hills", "jumping ditches", "crossing streams", "running through fields",
            "exploring woods", "finding animal tracks", "learning nature names", "picking flowers", "picking berries",
            "playing pretend pirates", "playing pretend soldiers", "playing pretend hunters", "pretend explorers", "pretend merchants",
            "making simple toys", "making whistles", "making small balls", "making slingshots", "playing with spinning tops"
        ] #255
        friend_habits_f_kid = [
            "playing with dolls", "playing with dollhouses", "sewing small items together", "learning embroidery", "learning knitting",
            "learning crochet", "practicing needlework", "drawing together", "painting together", "sharing sketches",
            "writing short letters", "sending letters to friends", "reading together", "sharing books", "telling stories",
            "reciting poems", "learning rhymes", "singing together", "learning songs", "playing musical instruments",
            "attending music lessons", "dancing together", "practicing dance steps", "playing pretend adults", "role-playing mothers",
            "role-playing teachers", "playing house", "playing school", "sharing toys", "swapping small gifts",
            "playing in gardens", "picking flowers", "arranging flowers together", "collecting leaves", "collecting feathers",
            "collecting shells", "playing with pets", "feeding small animals", "caring for pets", "walking in groups",
            "attending temple together", "reciting prayers", "helping parents with chores", "assisting siblings", "learning cooking skills",
            "helping with baking", "preparing simple meals", "learning household skills", "practicing manners", "hosting small tea parties",
            "attending tea parties", "sharing snacks", "sharing drinks", "helping friends with tasks", "learning social etiquette",
            "attending social lessons", "observing elders", "mimicking adults", "role-playing social events", "playing pretend social games",
            "playing pretend merchants", "playing pretend shopkeepers", "playing pretend seamstresses", "playing pretend teachers", "writing journals",
            "sharing journals", "reading aloud together", "telling folk tales", "sharing legends", "attending village fairs",
            "participating in craft activities", "making small crafts", "sharing craft materials", "learning lace making", "practicing sewing",
            "practicing embroidery stitches", "knitting small items", "crochet small items", "painting small objects", "coloring together",
            "drawing animals", "drawing landscapes", "making small toys", "sharing toys", "making small figures",
            "pretend animals play", "creating small puppet shows", "performing small plays", "acting out stories", "telling ghost stories",
            "playing ring games", "skipping rope", "jumping rope together", "hopscotch", "tag",
            "hide and seek", "chasing games", "playing with hoops", "rolling hoops", "playing with balls",
            "catching games", "throwing games", "swinging together", "climbing trees", "walking in woods",
            "exploring streams", "collecting stones", "collecting berries", "picking fruits", "gathering herbs",
            "learning about plants", "playing pretend doctors", "learning small remedies", "helping with herbs", "caring for siblings together",
            "practicing storytelling", "sharing experiences", "making small gifts", "crafting small jewelry", "beadwork together",
            "sharing needles", "sharing thread", "learning patterns", "practicing patterns", "writing poems together",
            "reciting poems", "sharing rhymes", "drawing story illustrations", "making miniature houses", "making miniature furniture",
            "attending music recitals", "learning to sing", "learning to play piano", "learning to play harpsichord", "performing duets",
            "attending dance lessons", "practicing ballet", "learning social dance", "hosting small gatherings", "attending gatherings",
            "visiting friends' homes", "receiving friends", "hosting tea", "attending tea", "helping prepare food",
            "helping prepare drinks", "attending charity lessons", "learning charitable work", "assisting in charity", "helping the poor",
            "sharing household tips", "learning household tips", "observing adults", "imitating adults", "role-playing adults",
            "practicing letters", "practicing handwriting", "drawing letters", "writing simple notes", "sharing notes",
            "reading letters", "exchanging letters", "learning basic arithmetic", "practicing counting", "learning patterns",
            "learning storytelling", "performing stories", "acting out fairy tales", "pretend school lessons", "practicing lessons",
            "sharing learning experiences", "teaching younger friends", "mentoring younger girls", "learning crafts together", "attending sewing circles",
            "attending quilting bees", "making small quilts", "sharing embroidery", "sharing knitting projects", "practicing stitching",
            "pretending to host events", "pretending to give parties", "playing pretend guests", "role-playing social events", "making friendship gifts",
            "exchanging friendship gifts", "learning etiquette", "practicing manners", "sharing manners tips", "observing social rules",
            "playing pretend shopkeepers", "pretend merchants", "playing pretend cooks", "pretend bakers", "pretend teachers",
            "pretend mothers", "pretend caretakers", "attending gardens together", "walking in gardens", "playing in flowerbeds",
            "picking flowers", "making flower chains", "making floral crowns", "sharing floral decorations", "attending temple classes",
            "reciting prayers", "learning hymns", "singing hymns", "memorizing verses", "sharing verses",
            "sharing songs", "making song lists", "playing small musical instruments", "sharing instruments", "practicing duets",
            "attending public events", "observing fairs", "participating in small games", "playing pretend soldiers", "playing pretend explorers",
            "role-playing adventures", "creating treasure hunts", "finding hidden items", "sharing discoveries", "learning about nature",
            "identifying plants", "identifying flowers", "watching animals", "observing birds", "observing insects",
            "catching insects", "collecting insects", "sharing insect collections", "making insect collections", "sharing findings",
            "creating stories about nature", "writing small stories", "illustrating stories", "making storybooks", "reading storybooks",
            "pretending to be historical figures", "role-playing royalty", "role-playing villagers", "role-playing merchants", "role-playing family",
            "playing pretend family", "sharing daily activities", "sharing experiences", "learning daily chores together", "practicing chores",
            "helping with household tasks", "learning domestic skills", "practicing domestic skills", "sharing knowledge", "teaching friends",
            "learning together", "observing crafts", "imitating crafts", "learning arts", "sharing arts skills",
            "drawing together", "painting together", "sharing art supplies", "practicing art techniques", "exchanging art creations",
            "visiting friends' gardens", "observing plants together", "picking fruits together", "gathering herbs together", "observing nature together",
            "learning social skills", "sharing advice", "practicing conversation", "playing conversation games", "playing storytelling games",
            "sharing folklore", "telling local legends", "sharing fairy tales", "acting out fairy tales", "performing together"
        ] #280
        shifts = [
            "more open", "more reserved", "more talkative", "more quiet", "more humorous", "more serious",
            "more honest", "more guarded", "more empathetic", "more distant", "more affectionate", "more aloof",
            "more playful", "more formal", "more competitive", "more cooperative", "more supportive", "more critical",
            "more relaxed", "more tense", "more attentive", "more distracted", "more expressive", "more restrained",
            "more adventurous", "more cautious", "more confident", "more shy", "more generous", "more stingy",
            "more patient", "more impatient", "more loyal", "more opportunistic", "more caring", "more indifferent",
            "more respectful", "more dismissive", "more willing to share", "more secretive", "more spontaneous", "more controlled",
            "more assertive", "more passive", "more affectionate physically", "more distant physically", "more forgiving", "more judgmental",
            "more humorous at inappropriate times", "more careful with humor", "more vulnerable", "more guarded emotionally",
            "more expressive with emotions", "more restrained emotionally", "more imaginative", "more pragmatic",
            "more willing to take risks", "more risk-averse", "more cooperative in groups", "more competitive in groups",
            "more apologetic", "more defensive", "more willing to compromise", "more insistent on own way", "more loyal under stress", "more self-protective under stress",
            "more attentive to others’ needs", "more self-focused", "more prone to gossip", "more discreet",
            "more open to advice", "more dismissive of advice", "more likely to confide secrets", "more likely to hide secrets",
            "more relaxed in appearance", "more careful with appearance", "more expressive with gestures", "more restrained gestures",
            "more enthusiastic", "more skeptical", "more comfortable with silence", "more nervous with silence",
            "more tolerant of quirks", "more critical of quirks", "more willing to try new things", "more conservative in choices",
            "more forgiving of mistakes", "more judgmental of mistakes", "more willing to ask for help", "more self-reliant",
            "more protective of friends", "more cautious with strangers", "more prone to teasing", "more cautious in conversation",
            "more likely to share personal opinions", "more likely to withhold opinions", "more expressive of likes/dislikes", "more reserved about preferences",
            "more empathetic in conflict", "more defensive in conflict", "more open to compromise", "more rigid in stance",
            "more playful in humor", "more sarcastic with strangers", "more warm", "more distant emotionally", "more dramatic",
            "more understated", "more spontaneous in storytelling", "more factual", "more imaginative in scenarios", "more literal",
            "more affectionate verbally", "more restrained verbally", "more willing to joke", "more cautious with jokes",
            "more attentive to body language", "more oblivious to body language", "more touchy-feely", "more reserved physically",
            "more inclusive", "more exclusive", "more willing to admit mistakes", "more defensive about errors",
            "more emotionally expressive", "more stoic", "more reflective", "more action-oriented", "more nurturing",
            "more detached", "more confident in abilities", "more self-conscious", "more impulsive", "more measured",
            "more collaborative", "more independent", "more curious", "more cautious", "more experimental",
            "more traditional", "more accepting", "more judgmental", "more relaxed socially", "more alert socially",
            "more protective", "more guarded", "more generous with time", "more stingy with time", "more attentive",
            "more distracted", "more demonstrative", "more private", "more creative", "more conventional",
            "more strategic", "more spontaneous in decisions", "more reliant on social cues", "more self-guided",
            "more empathetic in listening", "more dismissive in listening", "more prone to exaggerate", "more restrained in storytelling",
            "more expressive in facial expressions", "more neutral-faced", "more excitable", "more calm", "more competitive",
            "more cooperative", "more playful in games", "more rule-bound", "more prone to tease", "more serious",
            "more trusting", "more suspicious", "more willing to share resources", "more protective of resources",
            "more inclined to joke", "more formal", "more willing to give advice", "more likely to withhold advice", "more open to feedback",
            "more defensive of self", "more empathetic in problem solving", "more pragmatic in problem solving", "more patient in conflict",
            "more impatient in conflict", "more willing to compromise emotionally", "more rigid emotionally", "more vulnerable emotionally",
            "more guarded emotionally", "more spontaneous in plans", "more cautious in plans", "more willing to take initiative",
            "more likely to wait for others", "more physically active", "more sedentary", "more expressive of needs", "more self-reliant",
            "more likely to make fun of self", "more likely to make fun of others", "more supportive", "more competitive socially",
            "more willing to admit ignorance", "more likely to fake knowledge", "more forthcoming", "more secretive",
            "more talkative when comfortable", "more quiet when uncomfortable", "more affectionate nonverbally", "more distant nonverbally",
            "more confident in sharing ideas", "more cautious in sharing ideas", "more willing to reveal personal history", "more guarded about history",
            "more relaxed about norms", "more concerned with etiquette", "more likely to mentor", "more likely to observe",
            "more willing to risk embarrassment", "more likely to avoid embarrassment", "more expressive in gestures", "more reserved in gestures",
            "more willing to challenge", "more likely to conform", "more emotional in discussion", "more logical in discussion",
            "more likely to laugh easily", "more reserved with laughter", "more likely to offer help", "more likely to step back",
            "more likely to share opinions freely", "more likely to withhold opinions", "more tolerant of differences", "more judgmental of differences",
            "more willing to collaborate on tasks", "more likely to work solo", "more likely to disclose personal plans", "more likely to hide plans",
            "more inclined to cheer", "more likely to observe quietly", "more expressive of gratitude", "more restrained in gratitude",
            "more likely to express frustration openly", "more likely to conceal frustration", "more spontaneous with gifts", "more cautious with gifts",
            "more likely to offer praise", "more likely to hold back praise", "more expressive with encouragement", "more reserved with encouragement",
            "more likely to admit vulnerability", "more likely to mask vulnerability", "more willing to laugh at mistakes", "more likely to be embarrassed",
            "more likely to share secrets", "more likely to keep secrets", "more likely to ask for favors", "more likely to avoid asking",
            "more likely to initiate plans", "more likely to wait for others to initiate", "more protective of friends' feelings", "more focused on own feelings",
            "more likely to celebrate others' successes", "more likely to downplay successes", "more open to physical comfort", "more reserved with touch",
            "more expressive with voice tone", "more monotone", "more likely to tease gently", "more likely to tease harshly",
            "more likely to share personal joys", "more likely to conceal joys", "more likely to share personal sorrows", "more likely to conceal sorrows",
            "more likely to show impatience subtly", "more likely to show impatience overtly", "more likely to be tolerant", "more likely to be critical",
            "more inclined to take risks socially", "more cautious socially", "more likely to joke about self", "more likely to joke about others",
            "more inclined to be spontaneous in group decisions", "more inclined to follow group decisions", "more likely to initiate games", "more likely to join games",
            "more likely to share knowledge freely", "more likely to test knowledge first", "more likely to discuss personal experiences", "more likely to keep experiences private",
            "more likely to ask questions openly", "more likely to ask questions cautiously", "more likely to reveal mistakes", "more likely to conceal mistakes",
            "more likely to express opinions strongly", "more likely to moderate opinions", "more likely to express affection verbally", "more likely to express affection subtly",
            "more likely to offer help without being asked", "more likely to wait to be asked", "more likely to negotiate", "more likely to assert",
            "more likely to tease in fun", "more likely to tease critically", "more likely to share snacks", "more likely to keep snacks",
            "more likely to initiate conversation", "more likely to wait for conversation", "more likely to express admiration", "more likely to withhold admiration",
            "more likely to be vulnerable physically", "more likely to maintain distance physically", "more likely to take emotional risks", "more likely to avoid emotional risks",
            "more expressive with eyes", "more restrained with eyes", "more likely to display excitement", "more likely to contain excitement",
            "more likely to share small joys", "more likely to withhold small joys", "more likely to show disappointment openly", "more likely to conceal disappointment",
            "more likely to forgive quickly", "more likely to hold grudges", "more likely to accept suggestions", "more likely to resist suggestions",
            "more likely to act impulsively", "more likely to deliberate", "more likely to show trust immediately", "more likely to test trust first",
            "more likely to celebrate achievements", "more likely to downplay achievements", "more likely to express curiosity openly", "more likely to be cautious with curiosity",
            "more likely to initiate physical play", "more likely to wait for others to initiate", "more likely to share personal items", "more likely to guard personal items",
            "more likely to laugh together", "more likely to laugh privately", "more likely to express enthusiasm", "more likely to contain enthusiasm",
            "more likely to mirror friends’ behavior", "more likely to act independently", "more likely to reveal feelings", "more likely to hide feelings",
            "more likely to follow social cues", "more likely to ignore social cues", "more likely to challenge ideas", "more likely to conform",
            "more likely to display comfort openly", "more likely to maintain composure", "more likely to express tension", "more likely to mask tension",
            "more likely to share memories", "more likely to keep memories private", "more likely to express gratitude openly", "more likely to express gratitude subtly",
            "more likely to show respect verbally", "more likely to show respect nonverbally", "more likely to display confidence", "more likely to conceal confidence",
            "more likely to initiate physical gestures", "more likely to restrain physical gestures", "more likely to share personal humor", "more likely to share public humor",
            "more likely to apologize quickly", "more likely to delay apology", "more likely to offer reassurance", "more likely to withhold reassurance",
            "more likely to express empathy", "more likely to show detachment", "more likely to accept help", "more likely to handle alone",
            "more likely to encourage risk-taking", "more likely to discourage risk-taking", "more likely to show loyalty openly", "more likely to show loyalty subtly",
            "more likely to express curiosity about others", "more likely to maintain distance from others’ curiosity"
        ] #380 # friends, strangers, family, enemy, lover, frenemies
        loving_styles = [
            "affectionate", "passionate", "playful", "protective", "nurturing", "loyal", "committed",
            "adventurous", "intense", "gentle", "empathetic", "romantic", "physical", "verbal",
            "intellectual", "spiritual", "companionate", "selfless", "supportive", "expressive",
            "jealous", "possessive", "generous", "forgiving", "patient", "attentive", "devoted",
            "fun-loving", "practical", "emotional", "sentimental", "spontaneous", "intuitive",
            "playfully teasing", "protectively jealous", "fiercely loyal", "tender", "warm", "adoring",
            "obsessive", "dependable", "charismatic", "flirtatious", "quietly supportive", "romantically idealistic",
            "emotionally open", "intensely passionate", "caring", "reassuring"
        ] #50
        f_lover_habits = [
            "holding hands", "hugging", "kissing", "cuddling", "whispering sweet nothings", "writing love letters",
            "leaving love notes", "surprising with small gifts", "preparing favorite meals", "making breakfast in bed",
            "planning romantic dates", "watching sunsets together", "watching sunrises together", "sharing music playlists",
            "dancing together", "slow dancing", "attending concerts together", "attending plays together", "attending art galleries together",
            "going for walks together", "walking on the beach", "walking in parks", "holding hands in public", "sharing favorite books",
            "reading aloud together", "sharing poetry", "writing poetry for each other", "sharing secrets", "whispering secrets",
            "sharing personal stories", "confiding fears", "confiding dreams", "sharing ambitions", "discussing future plans",
            "planning trips together", "traveling together", "going on picnics", "watching movies together", "binge-watching series together",
            "cooking together", "baking together", "making desserts together", "experimenting with new recipes", "shopping together",
            "buying gifts for each other", "giving compliments", "playful teasing", "flirting", "sending sweet texts",
            "sending morning messages", "sending goodnight messages", "video calling regularly", "surprising with flowers", "leaving notes in pockets",
            "drawing or painting for each other", "making handmade gifts", "photographing each other", "creating scrapbooks", "attending workshops together",
            "taking walks in nature", "hiking together", "going for bike rides", "swimming together", "holding each other while watching storms",
            "stargazing together", "lying on the grass together", "sharing blankets", "watching fireworks together", "celebrating anniversaries",
            "writing lists of shared goals", "making joint vision boards", "creating playlists together", "teaching each other skills", "learning hobbies together",
            "exercising together", "running together", "yoga together", "dancing lessons together", "attending classes together",
            "playing games together", "board games", "card games", "video games", "puzzle-solving together",
            "building things together", "crafting together", "gardening together", "taking care of pets together", "shopping for home decor",
            "attending cultural events together", "visiting museums", "attending lectures together", "discussing books", "debating topics",
            "discussing philosophies", "sharing favorite quotes", "writing joint journals", "sharing daily reflections", "reflecting on memories together",
            "making each other laugh", "telling jokes", "playfully teasing", "encouraging hobbies", "supporting career goals",
            "supporting emotional growth", "listening actively", "being physically affectionate", "holding each other during movies", "sitting close during meals",
            "dressing up for each other", "sharing outfits", "shopping for clothes together", "taking photos together", "celebrating achievements",
            "planning surprises", "planning birthdays", "planning special dates", "celebrating milestones", "reminding each other of goals",
            "writing poems", "sharing poems", "drawing doodles for each other", "making funny notes", "sharing funny memes",
            "supporting during tough times", "giving emotional support", "giving practical support", "comforting each other", "listening without judgment",
            "sharing favorite foods", "cooking each other's favorite dishes", "tasting together", "exploring new cuisines", "going to cafes together",
            "making coffee together", "sharing drinks", "trying cocktails together", "attending wine tastings", "preparing cocktails for each other",
            "planning weekend getaways", "attending outdoor events", "going to the beach", "going to the mountains", "attending festivals together",
            "shopping for special occasions", "planning gifts", "writing cards", "organizing small surprises", "leaving notes in unexpected places",
            "attending social events together", "introducing each other to friends", "hosting dinners together", "inviting friends over", "meeting families",
            "celebrating holidays together", "planning holiday activities", "attending religious services together", "sharing traditions", "learning family recipes together",
            "taking classes together", "learning music together", "learning art together", "attending workshops", "learning languages together",
            "discussing favorite movies", "creating movie nights", "creating themed nights", "role-playing fun scenarios", "playing pretend games",
            "going to amusement parks", "visiting gardens", "visiting zoos", "taking day trips", "taking weekend trips",
            "sharing favorite scents", "applying perfume for each other", "choosing fragrances together", "giving scented gifts", "sharing bath routines",
            "taking baths together", "taking showers together", "washing each other's hair", "giving massages", "learning massage techniques together",
            "preparing breakfast in bed", "preparing lunch together", "preparing dinner together", "ordering favorite food for each other", "sharing snacks",
            "sharing desserts", "sharing candies", "making homemade treats", "planning surprise treats", "leaving small surprises",
            "sharing playlists", "creating playlists together", "attending concerts", "attending theater", "going to the opera",
            "attending musical performances", "attending poetry readings", "writing songs", "sharing songs", "learning songs together",
            "playing instruments together", "listening to music together", "attending fitness classes together", "going jogging", "going walking",
            "exploring new neighborhoods", "attending markets together", "browsing antique shops", "exploring bookstores", "shopping for art supplies",
            "painting together", "drawing together", "crafting together", "decorating spaces together", "arranging flowers together",
            "gardening together", "taking care of plants together", "building small projects together", "learning skills together", "supporting growth",
            "attending spiritual activities together", "meditating together", "doing yoga together", "doing breathing exercises together", "praying together",
            "sharing memories", "reminiscing", "looking at old photos", "talking about childhood", "sharing family stories",
            "planning future adventures", "dreaming together", "setting mutual goals", "creating joint vision boards", "discussing life plans",
            "teasing playfully", "flirting playfully", "laughing together", "being silly together", "sharing inside jokes",
            "supporting each other's hobbies", "encouraging passions", "learning each other's interests", "attending sports events together", "playing sports together",
            "watching games together", "discussing strategies", "attending cultural events", "exploring history together", "visiting museums",
            "learning together", "discovering new skills", "attending lectures together", "discussing philosophy", "debating ideas",
            "giving compliments", "appreciating efforts", "showing admiration", "expressing pride", "celebrating small victories",
            "comforting after failures", "reassuring during doubts", "supporting during stress", "sharing responsibilities", "planning together",
            "learning together", "teaching each other", "experimenting together", "trying new experiences together", "bonding over experiences",
            "taking photos together", "documenting memories", "creating scrapbooks", "writing joint journals", "creating memory books",
            "spending quiet time together", "reading together", "watching stars", "watching sunsets", "watching sunrises",
            "holding each other", "kissing cheeks", "kissing lips gently", "kissing forehead", "holding arms while walking",
            "whispering", "sharing personal thoughts", "sharing personal dreams", "sharing daily experiences", "celebrating small moments together"
        ] #294
        m_lover_habits = [
            "holding hands", "hugging from behind", "kissing on the forehead", "kissing on the lips", "resting head on partner's shoulder",
            "playful wrestling", "arm wrestling", "carrying partner", "lifting partner", "giving piggyback rides",
            "walking arm in arm", "protecting partner in crowds", "opening doors for partner", "pulling out chair", "paying for dates",
            "planning outdoor adventures", "hiking together", "canoeing together", "fishing together", "going hunting together",
            "camping together", "teaching survival skills", "building campfires together", "star gazing outdoors", "leading walks through nature",
            "planning weekend trips", "organizing excursions", "taking scenic drives", "riding horses together", "driving together",
            "going on long rides on carriages/boats", "teaching partner a skill", "teaching partner to swim", "teaching partner to ride", "teaching partner a sport",
            "playing games together", "chess matches", "backgammon matches", "card games", "board games",
            "playing musical instruments together", "singing together", "attending concerts", "organizing music nights", "writing songs together",
            "attending plays or performances", "participating in plays", "acting in small skits", "telling stories", "reading aloud",
            "writing love letters", "leaving surprise notes", "writing poetry", "reciting poetry", "sharing favorite books",
            "debating ideas", "discussing philosophy", "talking about politics", "sharing dreams", "sharing fears",
            "encouraging partner", "supporting ambitions", "advising on challenges", "giving pep talks", "reassuring partner",
            "preparing meals", "grilling together", "cooking together", "teaching recipes", "making coffee/tea",
            "planning surprises", "giving gifts", "making handmade gifts", "fixing things for partner", "building furniture together",
            "doing DIY projects together", "carving wood together", "learning crafts together", "attending workshops", "teaching partner new skills",
            "watching sports together", "playing sports together", "going for runs together", "practicing archery", "playing lawn games",
            "attending local fairs", "visiting markets", "shopping for unique items", "collecting antiques together", "exploring curiosities",
            "planning romantic evenings", "lighting candles", "setting up picnics", "preparing cozy spaces", "surprising with music",
            "giving massages", "helping partner dress", "adjusting clothes", "fixing hair", "brushing partner's hair",
            "hugging during storms", "holding during fear", "protecting partner physically", "walking partner home safely", "standing guard",
            "playful teasing", "inside jokes", "flirting", "whistling for attention", "calling partner nicknames",
            "sending messages", "texting love notes", "sending morning greetings", "sending goodnight messages", "video calling",
            "documenting memories", "taking photos together", "creating scrapbooks", "making small gifts", "writing daily reflections together",
            "organizing parties together", "hosting friends", "inviting couples over", "attending family events", "introducing to friends",
            "celebrating birthdays", "celebrating milestones", "throwing surprise parties", "reminding of anniversaries", "writing celebration cards",
            "planning sports activities", "organizing competitions", "teaching partner games", "playing practical jokes", "competing playfully",
            "sharing drinks", "tasting new beverages", "making cocktails", "brewing coffee together", "experimenting with drinks",
            "going on adventures", "exploring forests", "exploring rivers", "mountain climbing", "canoe races",
            "sharing exercise routines", "teaching exercises", "practicing boxing", "fencing practice", "archery practice",
            "attending lectures", "discussing science", "discussing inventions", "learning new trades", "building models",
            "planning future trips", "setting shared goals", "making joint plans", "vision boards together", "mapping adventures",
            "teaching partner self-defense", "showing practical skills", "sharing survival tips", "working on cars", "teaching repairs",
            "sharing traditions", "attending religious services", "learning family rituals", "explaining history", "sharing ancestral stories",
            "sharing hobbies", "watching movies together", "creating themed nights", "role-playing adventures", "playing strategy games",
            "cheering together", "encouraging each other", "giving verbal praise", "giving physical encouragement", "guiding through challenges",
            "watching stars", "observing nature", "talking about wildlife", "sharing discoveries", "pointing out constellations",
            "preparing for winter together", "stacking firewood", "keeping warm together", "attending festivals", "learning festival dances",
            "organizing hunts", "organizing boat trips", "building forts", "crafting together", "drawing together",
            "painting together", "learning artistic skills", "taking care of pets", "walking pets together", "training animals together",
            "attending auctions", "bidding together", "collecting items together", "shopping together", "organizing collections",
            "planning cultural visits", "visiting museums", "learning history together", "attending exhibits", "visiting galleries",
            "exchanging favorite quotes", "reading aloud", "memorizing lines", "sharing stories from childhood", "sharing personal experiences",
            "teaching partner practical tasks", "fixing broken items", "carrying heavy objects", "assisting in chores", "cooperating on tasks",
            "celebrating small victories", "acknowledging achievements", "comforting after setbacks", "reassuring after failures", "planning long-term goals",
            "discussing family future", "sharing ambitions", "planning joint projects", "learning new languages", "practicing languages together",
            "attending theater", "visiting opera", "going to concerts", "attending music recitals", "discussing music",
            "attending debates", "hosting discussion circles", "organizing book readings", "writing short stories together", "sharing literary opinions",
            "giving heartfelt compliments", "surprising with flowers", "preparing favorite snacks", "sharing favorite meals", "learning each other's tastes",
            "expressing love verbally", "expressing love physically", "holding during storms", "walking together at night", "sharing warmth",
            "planning playful games", "teasing lovingly", "creating adventures", "going for spontaneous trips", "sharing laughter",
            "resting together", "napping together", "spending quiet evenings", "reading together", "watching performances together"
        ] #260
        bored_habits = [
            "sketching", "drawing doodles", "writing in a journal", "writing letters", "writing poems",
            "reading a book", "re-reading favorite passages", "organizing books", "sorting papers", "cleaning a desk",
            "tidying a room", "dusting surfaces", "rearranging furniture", "polishing silver", "polishing shoes",
            "folding clothes", "mending clothes", "sewing a patch", "embroidering", "knitting",
            "crocheting", "weaving small crafts", "making paper crafts", "origami", "making small models",
            "carving wood", "whittling sticks", "practicing calligraphy", "learning a new language", "memorizing poetry",
            "reciting poetry", "singing", "practicing an instrument", "tuning instruments", "creating a song",
            "listening to sounds outside", "birdwatching", "studying plants", "collecting leaves", "pressing flowers",
            "drawing plants", "making a nature journal", "watching clouds", "counting clouds", "tracking weather patterns",
            "walking", "exploring the neighborhood", "walking in nature", "going to a park", "sitting by a river",
            "skipping stones", "playing simple ball games", "jumping rope", "practicing handstands", "climbing trees",
            "playing tag", "hide and seek", "collecting rocks", "arranging rocks", "building small stone piles",
            "making mud sculptures", "observing insects", "catching insects", "studying insects", "collecting shells",
            "observing water patterns", "watching animals", "feeding birds", "making a bird feeder", "sketching animals",
            "creating a scavenger hunt", "drawing maps", "making treasure maps", "inventing games", "practicing juggling",
            "playing with hoops", "rolling hoops", "practicing balance", "walking on logs", "skipping stones",
            "making small tools", "fixing small objects", "sharpening pencils or knives", "cleaning tools", "polishing metals",
            "preparing herbs", "sorting seeds", "planting seeds", "watering plants", "pulling weeds",
            "making a small garden plan", "arranging flowers", "picking flowers", "making flower chains", "making garlands",
            "practicing knots", "tying ropes", "braiding strings", "braiding hair", "experimenting with hairstyles",
            "decorating a room", "making paper decorations", "folding napkins creatively", "setting up a table", "preparing snacks",
            "baking simple items", "mixing dough", "rolling dough", "cutting shapes from dough", "making tea",
            "experimenting with recipes", "inventing a recipe", "reading cookbooks", "practicing measurements", "observing kitchen tools",
            "listening to birds", "listening to wind", "whistling", "humming", "practicing breathing exercises",
            "meditating", "stretching", "practicing yoga", "light exercises", "practicing swordplay (wooden swords)",
            "practicing archery", "practicing fencing stances", "running races", "timing self on races", "doing jumping exercises",
            "learning to skip stones", "making paper boats", "floating boats on water", "watching boats", "sketching water",
            "practicing drawing faces", "drawing hands", "drawing animals", "drawing landscapes", "drawing architecture",
            "writing short stories", "inventing characters", "inventing plots", "making maps for stories", "writing letters to fictional friends",
            "playing mental games", "solving riddles", "creating riddles", "memorizing facts", "reciting facts",
            "practicing arithmetic", "doing mental math", "making patterns with objects", "sorting items by size", "sorting items by color",
            "observing shadows", "tracing shadows", "drawing from shadows", "studying light patterns", "counting objects",
            "practicing memory games", "listing items in memory", "repeating poems from memory", "learning songs by heart", "practicing lyrics",
            "making small jewelry", "stringing beads", "twisting threads", "making friendship bracelets", "making small charms",
            "exploring attics", "exploring basements", "organizing stored items", "inventing stories about objects", "pretending historical scenarios",
            "practicing speeches", "reciting monologues", "making small sculptures", "modeling clay", "folding fabric creatively",
            "doodling patterns", "making small stamps", "stamping patterns", "making a personal symbol", "making a secret code",
            "inventing games with rules", "writing game rules", "playing indoor games", "playing outdoor games", "running obstacle courses",
            "practicing stealth games", "creating hideouts", "building small forts", "drawing battle maps", "practicing mock duels",
            "writing lists of goals", "writing dreams", "making to-do lists", "practicing etiquette", "reciting quotes",
            "writing reminders", "tracking weather", "watching seasons change", "counting days", "observing time passing",
            "practicing mindfulness", "deep breathing", "watching the sky", "tracking sun position", "observing moon phases",
            "making a small diary", "recording daily events", "writing reflections", "drawing moods", "coloring pages",
            "practicing patience tasks", "folding origami", "assembling puzzles", "making patterns with stones", "counting leaves",
            "making a nature collection", "labeling items", "tracking insect life", "sketching maps of neighborhood", "making small banners",
            "practicing climbing safely", "jumping over small obstacles", "practicing rolling techniques", "learning to fall safely", "balancing on beams",
            "pretending adventures", "acting out scenes", "role-playing stories", "creating character profiles", "writing dialogues",
            "singing aloud", "practicing vocal exercises", "memorizing songs", "making instruments from household items", "drumming on surfaces",
            "experimenting with rhythms", "creating small dances", "performing dances", "practicing gestures", "mimicking movements",
            "organizing collections", "cataloging items", "counting collections", "sorting coins", "sorting shells",
            "sketching surroundings", "writing about surroundings", "observing wildlife", "noting animal behavior", "drawing insects",
            "making nature rubbings", "sketching textures", "pressing leaves", "collecting seeds", "studying seeds",
            "tracing hand shadows", "tracing objects", "drawing from observation", "writing lists of objects", "inventing new uses for objects",
            "making patterns in sand", "making patterns in dirt", "rolling sticks", "throwing sticks", "building with stones",
            "stacking wood", "tying knots", "making rope crafts", "practicing braiding", "making simple clothing repairs",
            "learning small life skills", "preparing for chores", "tidying spaces", "creating small routines", "observing family members",
            "writing fictional dialogues", "imagining conversations", "pretending to be historical figures", "recreating stories", "acting out fairy tales",
            "inventing imaginary games", "making codes", "writing secret notes", "hiding notes", "finding hidden items"
        ] #290
        # ----------------------------------------------------- #

        o=randint(0,3)
        if o>1 or not injection_activated:
            eating_habit=eating_habits[randint(0,len(eating_habits)-1)]
        else:
            if o==1:
                eating_habit=dad["Habits"]["Eating"]
            else:
                eating_habit=mom["Habits"]["Eating"]
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            danger_reaction=danger_reactions[randint(0,len(danger_reactions)-1)]
        else:
            if o==1:
                danger_reaction=dad["Habits"]["Danger Reaction"]
            else:
                danger_reaction=mom["Habits"]["Danger Reaction"]
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            sleeping_habit=sleeping_habits[randint(0,len(sleeping_habits)-1)]
        else:
            if o==1:
                sleeping_habit=dad["Habits"]["Sleeping"]
            else:
                sleeping_habit=mom["Habits"]["Sleeping"]
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            av_sleeping_hour=av_sleeping_hours[randint(0,len(av_sleeping_hours)-1)]
        else:
            if o==1:
                av_sleeping_hour=dad["Habits"]["Sleeping Hours"]
            else:
                av_sleeping_hour=mom["Habits"]["Sleeping Hours"]
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            loving_style=loving_styles[randint(0,len(loving_styles)-1)]
        else:
            if o==1:
                loving_style=dad["Habits"]["Loving"]
            else:
                loving_style=mom["Habits"]["Loving"]
        
        

        character_code["Habits"]["Eating"]=eating_habit
        character_code["Habits"]["Danger Reaction"]=danger_reaction
        character_code["Habits"]["Sleeping"]=sleeping_habit
        character_code["Habits"]["Sleeping Hours"]=av_sleeping_hour
        character_code["Habits"]["Loving"]=loving_style

        if gender==m:
            o=randint(0,2)
            if o>0 or not injection_activated:
                lover_habit=m_lover_habits[randint(0,len(m_lover_habits)-1)]
            else:
                lover_habit=dad["Habits"]["Dating"]
        else:
            o=randint(0,2)
            if o>0 or not injection_activated:
                lover_habit=f_lover_habits[randint(0,len(f_lover_habits)-1)]
            else:
                lover_habit=mom["Habits"]["Dating"]
        character_code["Habits"]["Dating"]=lover_habit
        

        o=randint(0,5)
        if o>1 or not injection_activated:
            bored_habit=bored_habits[randint(0,len(bored_habits)-1)]
        else:
            if o==1:
                bored_habit=dad["Habits"]["Bored"]
            else:
                bored_habit=mom["Habits"]["Bored"]
        character_code["Habits"]["Bored"]=bored_habit
        
        if gender==m:
            o=randint(0,3)
            if o>0 or not injection_activated:
                if age<14:
                    friend_habit = friend_habits_m_kid[randint(0, len(friend_habits_m_kid)-1)]
                else:
                    friend_habit=friend_habits_m[randint(0,len(friend_habits_m)-1)]
            else:
                friend_habit=dad["Habits"]["Hanging Out"]
        else:
            o=randint(0,3)
            if o>0 or not injection_activated:
                if age<14:
                    friend_habit = friend_habits_f_kid[randint(0, len(friend_habits_f_kid)-1)]
                else:
                    friend_habit = friend_habits_f[randint(0, len(friend_habits_f)-1)]
            else:
                friend_habit=mom["Habits"]["Hanging Out"]
        character_code["Habits"]["Hanging Out"]=friend_habit
        
        num=randint(0,100)
        num2=randint(0,100)
        if networth=="extreme poverty" or networth=="poverty":
            if gender==m:
                if num<8:
                    club=m_clubs[randint(0,214)]
                else:
                    club="no clubs"
                if num2<10:
                    hobby=l_m_hobbies[randint(0,470)]
                else:
                    hobby="no hobbies"
            else:
                if num<5:
                    club=f_clubs[randint(0,229)]
                else:
                    club="no clubs"
                if num2<20:
                    hobby=l_f_hobbies[randint(0,377)]
                else:
                    hobby="no hobbies"
        elif networth =="comfort" or networth=="unreliable comfort":
            if gender==m:
                if num<20:
                    club=m_clubs[randint(0,214)]
                else:
                    club="no clubs"
                if num2<45:
                    hobby=l_m_hobbies[randint(0,470)]
                else:
                    hobby="no hobbies"
            else:
                if num<17:
                    club=f_clubs[randint(0,229)]
                else:
                    club="no clubs"
                if num2<60:
                    hobby=l_f_hobbies[randint(0,377)]
                else:
                    hobby="no hobbies"
        else:
            if gender==m:
                if num<70:
                    club=m_clubs[randint(0,214)]
                else:
                    club="no clubs"
                if num2<95:
                    hobby=h_m_hobbies[randint(0,456)]
                else:
                    hobby="no hobbies"
            else:
                if num<75:
                    club=f_clubs[randint(0,229)]
                else:
                    club="no clubs"
                if num2<99:
                    hobby=h_f_hobbies[randint(0,253)]
                else:
                    hobby="no hobbies"
        
        if injection_activated:
            o=randint(0,2)
            if o==2:
                if Geno=="He":
                    club=dad["Routine"]["Club"]
                else:
                    club=mom["Routine"]["Club"]
            
            o=randint(0,2)
            if o==2:
                if Geno=="He":
                    hobby=dad["Routine"]["Hobby"]
                else:
                    hobby=mom["Routine"]["Hobby"]
            

        character_code["Routine"]["Club"]=club
        character_code["Routine"]["Hobby"]=hobby
        
        num=randint(0,100)
        if num<80:
            friend_num = randint(0, 5)
        else:
            friend_num=randint(6,15)
        num=randint(0,100)
        if num<80:
            close_friend_num = randint(0, 1)
        else:
            close_friend_num=randint(2,5)
        num=randint(0,100)
        if num<80:
            work_partner_num=randint(0,6)
        else:
            work_partner_num = randint(7, 15)
        talking_habits = [
            "interrupting frequently", "pausing before answering", "answering immediately", "asking clarifying questions", "repeating oneself",
            "rephrasing statements", "overexplaining", "using examples", "giving analogies", "telling stories",
            "digressing from topic", "sticking to topic", "redirecting conversation", "changing topics abruptly", "asking rhetorical questions",
            "answering rhetorical questions", "asking personal questions", "answering personal questions", "giving personal anecdotes", "giving historical anecdotes",
            "summarizing points", "restating points", "clarifying points", "overclarifying points", "simplifying complex ideas",
            "complicating simple ideas", "giving step-by-step explanations", "jumping between points", "using lists in speech", "using comparisons",
            "using metaphors", "using similes", "using idioms", "using proverbs", "citing authorities",
            "referencing personal experience", "referencing shared experiences", "referencing common knowledge", "using hypotheticals", "posing hypotheticals",
            "asking for agreement", "seeking confirmation", "anticipating objections", "addressing objections", "asking for opinions",
            "giving opinions", "giving unsolicited advice", "asking for advice", "giving warnings", "giving reassurances",
            "making suggestions", "making proposals", "making offers", "making requests", "making demands",
            "asserting dominance", "yielding to others", "negotiating terms", "appealing to emotions", "appealing to logic",
            "appealing to ethics", "appealing to authority", "asking leading questions", "answering directly", "answering indirectly",
            "clarifying ambiguity", "introducing ambiguity", "highlighting details", "skipping details", "overemphasizing points",
            "underemphasizing points", "giving context", "skipping context", "comparing past and present", "drawing contrasts",
            "drawing similarities", "drawing lessons", "posing challenges", "challenging assumptions",
            "acknowledging others", "praising others", "criticizing others", "deflecting praise", "deflecting criticism",
            "redirecting blame", "taking responsibility", "admitting uncertainty", "pretending certainty", "hedging statements",
            "making absolute statements", "making generalizations", "making exceptions", "citing examples selectively", "using anecdotes selectively",
            "appealing to emotions subtly", "appealing to emotions overtly", "asking clarifying follow-ups", "giving clarifying follow-ups", "echoing points",
            "paraphrasing others", "quoting others", "summarizing others' points", "agreeing with others", "disagreeing politely",
            "disagreeing bluntly", "teasing while speaking", "using humor to make points", "making jokes relevantly", "making jokes tangentially",
            "self-deprecating statements", "self-praising statements", "highlighting achievements", "downplaying achievements", "acknowledging failures",
            "justifying failures", "expressing uncertainty", "expressing confidence", "stating intentions", "stating doubts",
            "hinting intentions", "hinting doubts", "making predictions", "making assumptions", "checking assumptions",
            "posing hypothetical scenarios", "analyzing scenarios", "giving examples from scenarios", "using analogies from scenarios", "asking reflective questions",
            "reflecting on own words", "reflecting on others' words", "summarizing conversation", "redirecting conversation", "probing deeper",
            "asking clarifying definitions", "giving definitions", "explaining processes", "explaining outcomes", "giving consequences",
            "posing counterarguments", "addressing counterarguments", "giving evidence", "citing sources", "referring to texts",
            "inviting discussion", "participating in discussion", "interrupting for clarification", "interrupting to agree", "interrupting to disagree",
            "using hypothetical examples", "giving moral examples", "giving logical examples", "giving emotional examples", "asking moral questions",
            "posing logical puzzles", "challenging logic", "questioning logic", "drawing analogies", "comparing scenarios",
            "stating rules", "pointing out exceptions", "highlighting contradictions", "highlighting consistencies", "reframing arguments",
            "restating arguments", "simplifying arguments", "complicating arguments", "anticipating misinterpretations", "clarifying misinterpretations",
            "seeking clarification", "giving clarification", "checking understanding", "confirming understanding", "reiterating points",
            "adding context", "reducing context", "referring to authority", "questioning authority", "using qualifiers",
            "omitting qualifiers", "expressing urgency", "downplaying urgency", "asking permission to speak", "asserting right to speak",
            "acknowledging interruptions", "ignoring interruptions", "bringing attention back to topic", "distracting with side topic", "digressing intentionally",
            "digressing unintentionally", "using lists in explanation", "using sequences in explanation", "stating objectives", "stating conclusions",
            "posing questions to engage", "posing questions rhetorically", "eliciting stories", "eliciting opinions", "eliciting facts",
            "eliciting emotions", "giving instructions", "clarifying instructions", "asking for repetition", "asking for rephrasing",
            "using contrast", "using comparison", "highlighting irony", "highlighting humor", "highlighting tragedy",
            "stating consequences", "stating alternatives", "giving warnings", "giving reassurances", "expressing doubts",
            "expressing confidence", "asking for verification", "giving verification", "emphasizing points", "de-emphasizing points",
            "checking reactions", "modifying speech based on reaction", "pausing for effect", "pausing to listen", "pausing to think",
            "backtracking statements", "correcting oneself", "correcting others", "acknowledging correction", "resisting correction",
            "agreeing partially", "agreeing fully", "disagreeing partially", "disagreeing fully", "negotiating meaning",
            "providing alternatives", "offering solutions", "asking for solutions", "suggesting methods", "requesting feedback",
            "giving feedback", "clarifying feedback", "requesting opinion", "giving opinion", "summarizing opinion",
            "checking for agreement", "seeking consensus", "building consensus", "challenging assumptions politely", "challenging assumptions bluntly",
            "asking for elaboration", "giving elaboration", "asking for evidence", "giving evidence", "highlighting implications",
            "stating relevance", "questioning relevance", "reframing relevance", "drawing inferences", "drawing conclusions",
            "posing reflective questions", "asking rhetorical questions", "making declarative statements", "making tentative statements", "hedging",
            "speculating", "hypothesizing", "providing context", "removing context", "setting examples",
            "asking for examples", "giving counterexamples", "referring to personal experience", "referring to others’ experience", "invoking traditions",
            "invoking rules", "invoking logic", "invoking ethics", "posing ethical questions", "challenging ethical stances",
            "using repetition for emphasis", "using paraphrase for clarity", "using restatement for understanding", "asking reflective questions", "prompting thought",
            "drawing contrasts between ideas", "highlighting similarities between ideas", "summarizing different viewpoints", "emphasizing minority viewpoints", "highlighting majority viewpoints",
            "anticipating objections", "addressing objections", "refuting objections", "acknowledging objections", "posing follow-up questions",
            "modifying statements", "softening statements", "strengthening statements", "redirecting discussion", "reinforcing discussion",
            "explaining implications", "explaining consequences", "eliciting examples", "clarifying examples", "drawing lessons",
            "posing challenges", "accepting challenges", "proposing compromises", "negotiating compromises", "referring to precedents",
            "drawing analogies", "asking analogies", "using hypotheticals", "posing hypotheticals", "eliciting hypotheticals",
            "summarizing past conversation", "referencing past conversation", "bringing up future considerations", "posing future questions", "exploring potential outcomes",
            "asking for clarification repeatedly", "giving clarification repeatedly", "restating for emphasis", "highlighting nuances", "emphasizing details",
            "downplaying details", "asking sequential questions", "giving sequential answers", "linking points", "breaking down points", "categorizing points",
            "grouping ideas", "comparing ideas", "contrasting ideas", "highlighting inconsistencies", "highlighting consistencies",
            "inviting discussion from others", "redirecting discussion to others", "acknowledging others' contributions", "building on others' points", "challenging politely",
            "challenging bluntly", "expressing curiosity", "expressing skepticism", "expressing wonder", "expressing caution", "expressing certainty",
            "inviting reflection", "prompting reflection", "guiding reflection", "posing thought experiments", "responding to thought experiments",
            "checking comprehension", "asking comprehension questions", "testing understanding", "confirming understanding", "eliciting clarification",
            "clarifying misunderstandings", "requesting repetition of information", "requesting rephrasing", "giving additional context", "providing background", "linking to prior knowledge",
            "drawing cause and effect", "posing causal questions", "hypothesizing causes", "exploring effects", "linking events sequentially",
            "posing contingency questions", "suggesting contingencies", "exploring contingencies", "speculating on alternatives", "discussing potential risks",
            "highlighting opportunities", "emphasizing priorities", "asking about priorities", "clarifying priorities", "negotiating priorities",
            "checking assumptions", "challenging assumptions", "confirming assumptions", "modifying assumptions", "exploring assumptions",
            "drawing comparisons with external events", "drawing parallels with history", "drawing lessons from past", "projecting future outcomes", "anticipating challenges"
        ] #387
        voices = [
            "deep", "high-pitched", "low", "raspy", "gravelly", "breathy", "whispery", "husky", "smooth", "soft",
            "harsh", "rough", "thin", "full", "resonant", "vibrant", "strong", "weak", "tense", "relaxed",
            "warm", "cold", "sharp", "flat", "melodic", "monotone", "sing-song", "nasal", "hollow", "echoing",
            "tinny", "throaty", "guttural", "cracking", "strained", "hoarse", "whining", "brittle", "fragile", "airy",
            "breathy whisper", "rasping whisper", "sibilant", "slurred", "sloppy", "slushy", "muffled", "muted", "droning", "humming",
            "choppy", "staccato", "smooth flowing", "sustained", "vibrato", "trembling", "quivering", "shaky", "warbling", "fluttering",
            "growling", "snarling", "snapping", "purring", "buzzing", "hissing", "spitting", "gasping", "panting", "wheezing",
            "gurgling", "croaking", "chirping", "clucking", "cooing", "cackling", "chuckling", "laughing", "giggle-like", "snickering",
            "snorting", "sighing", "moaning", "groaning", "whimpering", "yelping", "howling", "screaming", "shouting", "calling",
            "hollering", "bellowing", "yelling", "chanting", "intoning", "reciting", "muttering", "mumbling", "rambling", "prattling",
            "babbling", "jabbering", "blabbering", "blustering", "stammering", "stuttering", "hesitant", "pausing", "gasping", "catching breath",
            "panting rapidly", "breathless", "whispering urgently", "soft-spoken", "quiet", "loud", "thunderous", "explosive", "forceful", "commanding",
            "authoritative", "assertive", "domineering", "gentle", "tender", "caressing", "reassuring", "comforting", "soothing", "melancholic",
            "sad", "mournful", "wistful", "lonely", "dreamy", "distant", "dull", "flat-toned", "neutral", "coldly precise",
            "clinical", "mechanical", "robotic", "monotone calm", "flat monotone", "neutral monotone", "angry", "irate", "furious", "resentful",
            "hostile", "bitter", "spiteful", "mocking", "sarcastic", "teasing", "playful", "joking", "cheerful", "happy",
            "joyful", "elated", "ecstatic", "excited", "enthusiastic", "passionate", "romantic", "seductive", "flirtatious", "loving",
            "caring", "warm-hearted", "friendly", "inviting", "welcoming", "encouraging", "motivating", "inspiring", "exhilarated", "energetic",
            "vigorous", "lively", "spirited", "confident", "bold", "brash", "cocky", "arrogant", "proud", "boastful",
            "determined", "resolute", "persistent", "stubborn", "tenacious", "defiant", "rebellious", "playful teasing", "mock-serious", "tongue-in-cheek",
            "matter-of-fact", "plainspoken", "honest", "direct", "frank", "candid", "blunt", "abrupt", "curt", "terse",
            "laconic", "economical", "succinct", "efficient", "precise", "exact", "rigid", "formal", "polite", "courteous",
            "respectful", "diplomatic", "tactful", "subtle", "nuanced", "expressive", "articulate", "eloquent", "poetic", "flowing",
            "oratorical", "dramatic", "emphatic", "urgent", "pressing", "exhorting", "imploring", "pleading", "begging", "praying",
            "chanting rhythmically", "singing", "humming melodically", "warbling softly", "intoning deeply", "vocalizing clearly", "enunciating carefully", "articulating fully", "rolling Rs", "elongating vowels",
            "slurring words", "mumbling softly", "muttering under breath", "giggling while speaking", "chuckling while speaking", "snickering quietly", "whining softly", "complaining loudly", "venting angrily", "sighing heavily",
            "breath catching", "catching air", "short phrases", "long sentences", "fragmented speech", "run-on sentences", "repetitive speech", "echoing words", "overlapping words", "rapid speech",
            "slow speech", "dragging words", "pausing between words", "stopping mid-sentence", "correcting oneself mid-sentence", "backtracking speech", "filling gaps with 'um'", "filling gaps with 'ah'", "filler words like 'like'", "filler words like 'you know'",
            "staccato speech", "choppy speech", "syncopated speech", "rhythmic speech", "cadenced speech", "sing-song intonation", "lilting intonation", "flat intonation", "rising intonation", "falling intonation",
            "ascending pitch patterns", "descending pitch patterns", "wavering pitch", "trilling sounds", "trembling voice", "quivering voice", "shaky voice", "hesitant voice", "uncertain voice", "confident voice",
            "assured voice", "dominant voice", "commanding voice", "authoritative voice", "gentle voice", "soft voice", "rough voice", "raspy voice", "scratchy voice", "gravelly voice",
            "hoarse voice", "strained voice", "tense voice", "relaxed voice", "airy voice", "breathy voice", "throaty voice", "nasal voice", "hollow voice", "full-bodied voice",
            "thin voice", "light voice", "dark voice", "warm voice", "cold voice", "bright voice", "dull voice", "metallic voice", "resonant voice", "echoing voice",
            "tinny voice", "bell-like voice", "vibrating voice", "buzzing voice", "fluttering voice", "warbling voice", "growling voice", "snarling voice", "purring voice", "gurgling voice",
            "hissing voice", "spitting voice", "gasping voice", "panting voice", "wheezing voice", "croaking voice", "chirping voice", "cooing voice", "cackling voice", "chuckling voice",
            "laughing voice", "giggle-like voice", "snickering voice", "yelping voice", "howling voice", "screaming voice", "shouting voice", "bellowing voice", "hollering voice", "chanting voice",
            "intoning voice", "reciting voice", "mumbling voice", "babbling voice", "jabbering voice", "blabbering voice", "blustering voice", "stammering voice", "stuttering voice", "hesitant voice",
            "pausing voice", "catching breath voice", "panting rapidly voice", "breathless voice", "whispering urgently", "soft-spoken voice", "quiet voice", "loud voice", "thunderous voice", "explosive voice"
        ] #380
        
        o=randint(0,2)
        if o==2 or not injection_activated:
            talking_habit=talking_habits[randint(0,len(talking_habits)-1)]
        else:
            if o==1:
                talking_habit=dad["Habits"]["Speaking Pattern"]
            else:
                talking_habit=mom["Habits"]["Speaking Pattern"]
        

        o=randint(0,2)
        if o==2 or not injection_activated:
            voice=voices[randint(0,len(voices)-1)]
        else:
            if o==1:
                voice=dad["Habits"]["Tone"]
            else:
                voice=mom["Habits"]["Tone"]
        

        

        character_code["Habits"]["Speaking Pattern"]=talking_habit
        character_code["Habits"]["Tone"]=voice

        ## TASTES
        values = [
            "honesty", "courage", "compassion", "loyalty", "respect", "freedom", "justice", "creativity", "patience", "kindness",
            "integrity", "ambition", "perseverance", "curiosity", "responsibility", "humility", "optimism", "generosity", "diligence", "self-discipline",
            "empathy", "adaptability", "fairness", "wisdom", "gratitude", "tolerance", "cooperation", "love", "friendship", "trustworthiness",
            "innovation", "practicality", "mindfulness", "forgiveness", "moderation", "initiative", "adventurousness", "spirituality", "security", "teamwork",
            "self-reliance", "determination", "openness", "perceptiveness", "enthusiasm", "self-awareness", "discipline", "courageousness", "honor", "compassionate action",
            "loyalty to family", "loyalty to friends", "citizenship", "hospitality", "altruism", "self-improvement", "resourcefulness", "independence", "ambitiousness", "self-respect",
            "prudence", "responsiveness", "charity", "modesty", "chastity", "discipline in speech", "discernment", "appreciation", "reliability", "efficiency",
            "humor", "serenity", "clarity", "openness to feedback", "self-control", "forbearance", "curiosity about others", "awareness", "zeal", "gentleness",
            "spiritual growth", "self-expression", "commitment", "endurance", "dedication", "carefulness", "awareness of consequences", "reflection", "acceptance", "mindset growth",
            "altruistic behavior", "selflessness", "authenticity", "courage in adversity", "emotional intelligence", "problem-solving", "cohesion", "adaptability to change", "inspiration", "influence",
            "mentorship", "vision", "innovation in work", "responsibility to community", "health", "well-being", "self-preservation", "honoring tradition", "cultural understanding", "fair treatment",
            "team loyalty", "innovation in thought", "leadership", "ethical behavior", "humbleness", "zealousness", "attention to detail", "protection of others", "self-sacrifice", "decisiveness",
            "practical wisdom", "appreciation of beauty", "creativity in arts", "patience in work", "emotional support", "spiritual awareness", "conscientiousness", "honoring elders", "mentoring youth", "visionary thinking",
            "curiosity about the world", "ethical leadership", "personal growth", "self-reflection", "curiosity in learning", "goal-setting", "humane treatment", "courage to speak up", "assertiveness", "persistence in adversity",
            "responsibility for others", "creativity in problem-solving", "cultural awareness", "environmental stewardship", "intellectual growth", "personal accountability", "devotion", "faithfulness", "ethical consistency", "self-knowledge",
            "self-confidence", "disciplined action", "intellectual curiosity", "emotional resilience", "impartiality", "attention", "balance", "self-kindness", "helpfulness", "sincerity",
            "zeal for life", "curiosity in arts", "innovation in technology", "dedication to craft", "responsibility to self", "fairness in judgment", "open-mindedness", "self-respect in action", "appreciation of knowledge", "humility in success",
            "resourceful thinking", "mentoring peers", "ethical problem-solving", "appreciation of diversity", "inclusiveness", "self-advocacy", "dedication to ideals", "honoring commitments", "commitment to truth", "supporting justice",
            "self-improvement in skill", "empathy in action", "courage to change", "respecting boundaries", "diligence in learning", "discipline in practice", "persistence in effort", "responsibility for environment", "grace under pressure", "self-determination",
            "dedication to family", "care for animals", "self-restraint", "ethical decision-making", "compassion for strangers", "protecting vulnerable", "appreciating arts", "curiosity in science", "personal integrity", "loyalty to principles",
            "self-expression through art", "growth mindset", "embracing challenges", "taking initiative", "sharing knowledge", "altruistic service", "cultural preservation", "personal courage", "compassionate leadership", "ethical entrepreneurship",
            "self-motivation", "strategic thinking", "collaboration", "curiosity in history", "respect for law", "discipline in time", "attention to ethics", "careful planning", "mental clarity", "spiritual discipline",
            "resilience", "emotional stability", "grit", "appreciation of nature", "intellectual honesty", "curiosity about people", "civic duty", "honoring promises", "focus", "commitment to learning",
            "self-reliance in adversity", "dedication to community", "ethical mentorship", "mindful living", "assertive communication", "ethical responsibility", "compassionate listening", "supporting others' growth", "knowledge", "attention to process",
            "responsible risk-taking", "creativity in thinking", "self-control in emotion", "self-discipline in habits", "patience with others", "tolerance for differences", "practical thinking", "fair competition", "ethical courage", "kindness in action",
            "experiences", "curiosity in travel", "appreciating heritage", "respect for elders", "commitment to sustainability", "self-awareness in relationships", "mindful communication", "personal honesty", "ethical consistency in work", "perseverance in study",
            "dedication to craft", "humility in learning", "vision for future", "care in decision-making", "mentorship in career", "altruism in profession", "ethical entrepreneurship", "support for peers", "dedication to excellence", "courage in ethics",
            "resilience in adversity", "empathy in leadership", "ethical advocacy", "creativity in solutions", "patience in teaching", "self-discipline in routine", "respect for diversity", "team collaboration", "dedication to fairness", "awareness of impact",
            "mindful reflection", "personal responsibility", "curiosity in philosophy", "curiosity in mathematics", "dedication to science", "innovation in research", "critical thinking", "ethical judgment", "mentoring others", "ethical stewardship",
            "cultural appreciation", "respect for customs", "dedication to art", "creativity in music", "curiosity in literature", "love of learning", "commitment to education", "supporting literacy", "emotional awareness", "responsible action",
            "dedication to craftmanship", "ethical business", "curiosity in engineering", "problem-solving skill", "analytical thinking", "strategic planning", "self-control under stress", "dedication to excellence in work", "respect for colleagues", "compassion in work",
            "tradition", "innovation", "honesty in work", "perseverance", "learning", "empathy", "creativity", "responsibility", "courage", "justice",
            "loyalty", "freedom", "community", "family", "friendship", "kindness", "reliability", "diligence", "patience", "self-improvement",
            "reflection", "mindfulness", "awareness", "adaptability", "accountability", "generosity", "curiosity", "ambition", "optimism", "humility",
            "balance", "self-respect", "authenticity", "perseverance through adversity", "ethical behavior", "open-mindedness", "teamwork", "mentoring", "spiritual growth", "intellectual growth",
            "personal courage", "self-expression", "ethical leadership", "environmental stewardship", "community service", "cultural awareness", "innovation in thought", "artistic expression", "discipline", "self-control",
            "problem-solving", "strategic thinking", "goal-setting", "diligence in work", "fairness in action", "support of others", "mentoring youth", "civic duty", "resilience", "emotional intelligence",
            "persistence", "decisiveness", "responsibility to others", "ethical consistency", "curiosity in knowledge", "innovation in work", "inspiration", "influence", "leadership", "guidance",
            "respect for law", "ethical entrepreneurship", "dedication", "contribution", "protection of vulnerable", "cultural preservation", "personal growth", "moral courage", "fairness", "honesty in work",
            "clarity", "reflection on experience", "mindful living", "ethical stewardship", "emotional stability", "mental clarity", "awareness of consequences", "ethical responsibility", "self-knowledge", "authenticity in relationships",
            "fairness in relationships", "generosity in action", "compassion in leadership", "diligence in study", "creativity in solutions", "perseverance in practice", "self-discipline in habits", "respect for colleagues", "collaboration", "support of peers",
            "ethical advocacy", "altruism", "problem-solving skills", "critical thinking", "strategic planning", "mentoring others", "ethical judgment", "analytical thinking", "leadership in community", "excellence in work",
            "cultural appreciation", "love of learning", "commitment to education", "literacy", "emotional awareness", "responsible action", "dedication to craftmanship", "ethical business", "creativity in music", "curiosity in literature",
            "dedication to science", "innovation in research", "curiosity in philosophy", "curiosity in mathematics", "innovation in engineering", "responsibility to environment", "ethical stewardship in profession", "self-expression through art", "mindfulness in communication", "ethical courage",
            "ethical problem-solving", "altruistic service", "commitment to ideals", "dedication to community", "ethical mentorship", "perseverance in study", "patience in teaching", "compassion in action", "dedication to excellence", "self-control in emotion"
        ] #450
        
        o=randint(0,2)
        if o==2 or not injection_activated:
            value1=values[randint(0,449)]
        else:
            if o==1:
                value1=dad["Values"][0]
            else:
                value1=mom["Values"][0]
        
        
        o=randint(0,2)
        if o==2 or not injection_activated:
            value2=values[randint(0,449)]
        else:
            if o==1:
                value2=dad["Values"][1]
            else:
                value2=mom["Values"][1]
        

        o=randint(0,2)
        if o==2 or not injection_activated:
            value3=values[randint(0,449)]
        else:
            if o==1:
                value3=dad["Values"][2]
            else:
                value3=mom["Values"][2]
        

        character_code["Values"].append(value1)
        character_code["Values"].append(value2)
        character_code["Values"].append(value3)

        tastes_in_food = [
            "sweet", "sour", "bitter", "salty", "umami", "savory", "spicy", "tangy", "smoky", "nutty",
            "creamy", "buttery", "cheesy", "earthy", "fruity", "citrusy", "herbal", "floral", "meaty", "gamey",
            "rich", "mild", "sharp", "tart", "zesty", "peppery", "gingery", "garlicky", "oniony", "lemony",
            "vinegary", "caramelized", "roasted", "toasted", "grilled", "fermented", "pickled", "briny", "sweet-and-sour", "spicy-sweet",
            "smoky-sweet", "umami-rich", "savory-sweet", "bitter-sweet", "cinnamon", "nutmeg", "clove", "cardamom", "vanilla", "honeyed",
            "maple", "molasses", "chocolatey", "coffee-like", "minty", "anise", "licorice", "tangy-sweet", "sour-sweet", "spicy-sour",
            "spicy-bitter", "herbal-bitter", "earthy-bitter", "citrus-bitter", "salty-sweet", "savory-bitter", "umami-bitter", "bready", "grainy", "malty",
            "oaky", "smoky-bitter", "spiced", "seasoned", "brandy-like", "wine-like", "vinegar-like", "fermented-soy", "pickled-vegetable", "roasted-nutty",
            "toasted-seed", "butterscotch", "caramel", "toffee", "sugar-coated", "honeyed-nutty", "maple-syrup", "molasses-rich", "peanutty", "almondy",
            "cashewy", "walnutty", "hazelnutty", "pistachio", "chocolate-bitter", "dark-chocolate", "milk-chocolate", "white-chocolate", "spicy-hot", "chili",
            "peppercorn", "cayenne", "paprika", "smoky-chili", "garam-masala", "curry", "turmeric", "saffron", "ginger-spiced", "clove-spiced",
            "cinnamon-spiced", "nutmeg-spiced", "herbal-fresh", "basil", "thyme", "oregano", "rosemary", "sage", "parsley",
            "cilantro", "dill", "chive", "tarragon", "marjoram", "bay-leaf", "lemongrass", "mint", "lavender", "rose",
            "orange-blossom", "violet", "elderflower", "hibiscus", "jasmine", "matcha-like", "green-tea", "algae-like", "seaweed", "kelp",
            "fishy", "shellfish-like", "oyster-like", "clam-like", "crab-like", "lobster-like", "meat-like", "beefy", "chicken-like", "porky",
            "lamb-like", "duck-like", "goose-like", "venison-like", "rabbit-like", "game-bird", "organ-meat", "liver-like", "kidney-like", "tripe-like",
            "offal-like", "mushroomy", "shiitake-like", "porcini-like", "morel-like", "truffle-like", "fermented-mushroom", "aged-cheese", "soft-cheese", "blue-cheese",
            "brie-like", "camembert-like", "cheddar-like", "parmesan-like", "goat-cheese", "sheep-cheese", "curd-like", "yogurt-like", "sour-cream-like", "buttermilk",
            "creamy-dairy", "milky", "custard-like", "pudding-like", "egg-yolk-rich", "egg-white-light", "bready-soft", "bready-crusty", "crumbly", "dense",
            "fluffy", "light", "airy", "chewy", "tender", "fibrous", "stringy", "crunchy", "crispy", "crackling",
            "crusty", "soft-crust", "gelatinous", "jelly-like", "pasty", "gooey", "sticky", "glazed", "syrupy", "juicy",
            "moist", "dry", "oily", "greasy", "fatty", "lean", "rich-fat", "low-fat", "acidic", "alkaline",
            "mineral", "metallic", "chalky", "gritty", "earthy", "peaty", "woody", "smoky-woody", "savory-earthy", "umami-earthy",
            "floral-fruity", "berry-like", "citrus-fruity", "tropical-fruity", "stone-fruit", "apple-like", "pear-like", "cherry-like", "plum-like", "peach-like",
            "nectarine-like", "apricot-like", "fig-like", "date-like", "raisin-like", "grape-like", "melon-like", "watermelon-like", "cantaloupe-like", "honeydew-like",
            "kiwi-like", "pineapple-like", "mango-like", "papaya-like", "banana-like", "plantain-like", "coconut-like", "pomegranate-like", "persimmon-like", "tangerine-like",
            "orange-like", "lime-like", "lemon-like", "grapefruit-like", "mandarin-like", "kumquat-like", "spiced-fruit", "candied-fruit", "dried-fruit", "fermented-fruit",
            "pickled-fruit", "preserved-fruit", "sweet-spicy", "sweet-salty", "sweet-bitter", "savory-salty", "savory-spicy", "savory-umami", "umami-salty", "umami-bitter", "umami-sweet",
            "smoky-savory", "herbal-savory", "green", "grassy", "leafy", "sea-salty", "briney", "fermented-savory", "pickled-savory", "spiced-savory",
            "cooked-vegetable", "raw-vegetable", "steamed", "boiled", "roasted-vegetable", "grilled-vegetable", "mashed", "pureed", "blended", "fermented-vegetable"
        ] #300
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            taste_food=tastes_in_food[randint(0,len(tastes_in_food)-1)]
        else:
            if o==1:
                taste_food=dad["Tastes"]["Food"]
            else:
                taste_food=mom["Tastes"]["Food"]
        
        character_code["Tastes"]["Food"]=taste_food
        art_deco_tastes = [
            "rococo", "baroque", "neoclassical", "chiaroscuro", "tenebrism", "fresco", "gilded", "ornamental", "symmetrical", "asymmetrical",
            "pastoral", "mythological", "religious", "portraiture", "landscape", "marble sculpture", "bronze sculpture", "wood carving", "stucco", "tapestry",
            "furniture carving", "intricate patterns", "floral motifs", "geometric motifs", "arabesque", "scrollwork", "cartouche", "cartoonish", "grotesque", "putti",
            "cherubs", "cupids", "angels", "angelic faces", "exaggerated curves", "delicate curves", "soft forms", "bold forms", "ornate frames", "lavish frames",
            "marquetry", "inlay work", "parquetry", "veneering", "lacquer", "polychrome", "pastel colors", "bright colors", "muted colors", "earth tones",
            "gold leaf", "silver leaf", "ivory detailing", "jade detailing", "fine porcelain", "ceramic glazes", "glasswork", "stained glass", "etched glass", "engraved metal",
            "silhouette art", "miniature painting", "cabinet painting", "illusionistic perspective", "foreshortening", "di sotto in sù", "illusionistic ceiling", "quadratura", "trompe l’oeil", "illusionistic fresco",
            "ornamented ceilings", "coffered ceilings", "vaulted ceilings", "decorative friezes", "cornices", "pilasters", "caryatids", "heraldic symbols", "monograms", "coats of arms",
            "cartouches with initials", "ribbons", "garlands", "festoon", "swags", "acanthus leaves", "vine motifs", "laurel wreaths", "drapery folds", "putti in relief",
            "classical columns", "Corinthian capitals", "Doric capitals", "Ionic capitals", "balustrades", "balconies", "grand staircases", "ornate fireplaces", "mirrored panels", "ornamented mirrors",
            "curved furniture", "cabriole legs", "canopy beds", "marble tables", "console tables", "secret compartments", "hidden drawers", "inlaid floors", "decorative rugs", "embroidered tapestries",
            "needlework panels", "silk fabrics", "velvet fabrics", "brocade fabrics", "damask fabrics", "chintz", "wallpaper patterns", "hand-painted wallpaper", "panelling", "boiserie",
            "stucco reliefs", "ceramic tiles", "faience", "majolica", "terracotta decorations", "encaustic tiles", "mosaic floors", "mosaic walls", "trompe l’oeil walls", "faux marble",
            "gesso decoration", "polychrome wood", "lacquered wood", "veneered wood", "cabinetry", "bookbinding decoration", "illuminated manuscripts", "calligraphy", "engraving", "etching",
            "printmaking", "allegorical scenes", "historical painting", "battle scenes", "naval scenes", "pastoral scenes", "court scenes", "aristocratic portraits", "royal portraits", "miniature portraits",
            "expressive faces", "dramatic gestures", "gestural painting", "dynamic composition", "static composition", "centralized composition", "diagonal composition", "triangular composition", "circular composition", "repetitive patterns",
            "ornamented borders", "floral borders", "scroll borders", "cartouche borders", "festoons", "swags", "garlands", "crown motifs", "sunburst motifs", "shell motifs",
            "winged figures", "putti groups", "cherub clusters", "ornamental frames", "gilded frames", "painted frames", "shadowed frames", "glossy surfaces", "matte surfaces", "textured surfaces",
            "smooth surfaces", "polished surfaces", "aged patina", "distressed finishes", "lacquered finishes", "varnished finishes", "oil-glazed surfaces", "stained wood", "painted wood", "burnished metal",
            "polished stone", "rough stone", "marble veining", "contrasting marble", "colored marble", "porcelain figurines", "ceramic figurines", "miniature sculptures", "bronze statuettes", "ivory carvings",
            "ornate jewelry", "cameos", "enamel work", "gem settings", "filigree", "chased metalwork", "engraved silver", "polished silver", "gilded silver", "gold ornaments",
            "decorative boxes", "snuff boxes", "casket decorations", "hand-painted decorations", "lacquer painting", "arabesque painting", "scroll motifs", "foliate motifs", "acanthus decoration", "grotesque decoration",
            "fleur-de-lis motifs", "heraldic motifs", "mask motifs", "festive decorations", "festival motifs", "ceremonial motifs", "grandiose decoration", "opulent decoration", "extravagant decoration", "playful decoration",
            "ornamental fountains", "garden statuary", "parterre design", "formal gardens", "wrought iron gates", "wrought iron balconies", "decorative railings", "balustrade ornamentation", "balcony carvings", "fence ornamentation",
            "ornamental urns", "planters", "flower arrangements", "ceramic vases", "decorative bowls", "hand-painted plates", "wall sconces", "chandeliers", "candelabra", "taper holders",
            "ornamental clocks", "grandfather clocks", "pendulum clocks", "table clocks", "ornamental mirrors", "trumeau mirrors", "decorative screens", "folding screens", "fireplace mantels", "overmantel decorations",
            "mantel clocks", "fireplace accessories", "decorative panels", "carved panels", "painted panels", "boiserie panels", "overdoor panels", "overwindow panels", "door ornaments", "window ornaments", "door knockers",
            "decorative handles", "ornamental hinges", "door surrounds", "window surrounds", "cornice moldings", "architrave moldings", "ceiling medallions", "ceiling roses", "cove ceilings", "vaulted ceilings",
            "coffered ceilings", "decorative friezes", "allegorical motifs", "symbolic motifs", "emblematic decoration", "festive painting", "banquet scenes", "musical scenes", "dance scenes", "theatrical scenes",
            "fantastical scenes", "exotic motifs", "oriental motifs", "chinoiserie", "turquerie", "japonisme", "rocaille", "rococo shells", "rococo scrolls", "rococo cartouches", "rococo foliage",
            "baroque grandeur", "baroque drama", "neoclassical restraint", "neoclassical symmetry", "classical columns", "Roman motifs", "Greek motifs", "medallions", "cameos", "reliefs",
            "bas-relief", "high-relief", "gilded relief", "plaster relief", "stucco relief", "fresco decoration", "ceiling fresco", "wall fresco", "ornamental painting", "decorative painting"
        ] #322
        f_fashion = [
            "wide pannier skirts", "hoop skirts", "corsets", "stomachers", "ruffled sleeves", "lace collars", "lace cuffs", "embroidered gowns", "silk gowns", "satin gowns",
            "velvet gowns", "tulle overlays", "pastel colors", "bright colors", "floral patterns", "striped patterns", "polka dots", "paisley patterns", "brocade fabrics", "damask fabrics",
            "chintz fabrics", "tapestry fabrics", "pearl embellishments", "beaded embellishments", "ribbon trims", "fringe trims", "fur trims", "feathered hats", "wide-brimmed hats", "tricorn hats",
            "bonnets", "mob caps", "capuchons", "lace headpieces", "hair ribbons", "silk gloves", "embroidered gloves", "fingerless gloves", "long gloves", "short gloves",
            "high-heeled shoes", "flat shoes", "pointed shoes", "padded heels", "buckled shoes", "slippers", "decorative fans", "folding fans", "feather fans", "lace fans",
            "shawls", "capelets", "mantles", "pelisses", "spencers", "waistcoats", "petticoats", "underskirts", "chemises", "shift dresses",
            "nightgowns", "morning gowns", "riding habits", "travel cloaks", "walking dresses", "ball gowns", "evening gowns", "day dresses", "house dresses", "aprons",
            "kerchiefs", "collars", "cuffs", "stockings", "silk stockings", "cotton stockings", "embroidered stockings", "garters", "sashes", "belts",
            "corsage ribbons", "brooches", "cameos", "lockets", "pendants", "necklaces", "chokers", "earrings", "rings", "bracelets",
            "hairpins", "wig accessories", "powdered wigs", "pouf hairstyles", "curls", "ringlets", "coiffures", "hair nets", "hair combs", "hair ornaments",
            "bows", "ribbons in hair", "flowers in hair", "lace mantillas", "veil caps", "embroidered caps", "pleated skirts", "tiered skirts", "ruffles", "flounces",
            "peplums", "decorative stomacher", "embroidered bodices", "boned bodices", "structured bodices", "fitted bodices", "gathered bodices", "ruffled bodices", "lace overlay", "tulle overlay", "satin overlay",
            "silk ribbons", "lace ribbons", "decorative trims", "embroidered hems", "decorated hems", "gold embroidery", "silver embroidery", "pastel embroidery", "floral embroidery", "geometric embroidery",
            "embroidered cuffs", "embroidered collars", "lace ruffles", "lace trim", "fur edging", "feather trim", "decorative buttons", "metal buttons", "pearl buttons", "jeweled buttons"
        ] #141
        m_fashion = [
            "tailcoats", "frock coats", "justaucorps", "waistcoats", "breeches", "knee-length trousers", "silk stockings", "cotton stockings", "buckled shoes", "high-heeled shoes",
            "tricorn hats", "bicorne hats", "cocked hats", "top hats", "powdered wigs", "queue wigs", "full-bottomed wigs", "tie wigs", "short wigs", "wig caps",
            "lace cravats", "linen cravats", "embroidered cravats", "neck stock", "ruffled collars", "shirt collars", "ruffed cuffs", "embroidered cuffs", "lace cuffs", "silk gloves",
            "leather gloves", "embroidered gloves", "fingerless gloves", "long gloves", "short gloves", "decorative swords", "saber belts", "sash belts", "buckled belts", "waist sashes",
            "coat buttons", "embroidered buttons", "metal buttons", "gold buttons", "silver buttons", "decorative embroidery", "gold embroidery", "silver embroidery", "floral embroidery", "geometric embroidery",
            "velvet fabrics", "silk fabrics", "wool fabrics", "linen fabrics", "cotton fabrics", "brocade fabrics", "damask fabrics", "plain fabrics", "striped fabrics", "checked fabrics",
            "patterned waistcoats", "solid waistcoats", "pastel waistcoats", "bright waistcoats", "embroidered waistcoats", "decorative waistcoats", "buttoned vests", "fitted vests", "loose vests", "pleated vests",
            "coat tails", "decorative hems", "ruffled hems", "fringed hems", "piped edges", "trimmed edges", "decorative cuffs", "lace overlays", "embroidered overlays", "silk overlays",
            "decorative stockings", "garter ties", "knee bands", "shoe buckles", "shoe straps", "spats", "decorative spats", "overshoes", "boots", "riding boots",
            "knee boots", "ankle boots", "gaiters", "cloak", "cape", "mantle", "overcoat", "travel coat", "walking coat", "formal coat",
            "evening coat", "morning coat", "summer coat", "winter coat", "coat embroidery", "coat trim", "coat lining", "satin lining", "silk lining", "fitted coat",
            "tailored coat", "loose coat", "decorative pockets", "embroidered pockets", "plain pockets", "vested pockets", "watch pocket", "fob pocket", "jabot", "ruffled jabot",
            "lace jabot", "shirt front", "ruffled shirt front", "embroidered shirt front", "plain shirt front", "linen shirt", "cotton shirt", "silk shirt", "decorative shirt", "plain shirt",
            "collar pins", "cuff links", "neck chains", "pendants", "decorative rings", "signet rings", "bracelets", "watch chains", "pocket watches", "decorative buttons"
        ] #140

        cheers = [
            "horse racing", "fencing matches", "jousting tournaments", "archery contests", "duels", "gladiatorial displays", "bull baiting", "bear baiting", "cockfighting", "dog fighting",
            "hunting", "fox hunting", "stag hunting", "boar hunting", "falconry", "bird watching", "fishing competitions", "sailing regattas", "rowing races", "canoe races",
            "swimming contests", "marathon walking", "running races", "sword fighting exhibitions", "military drills", "parade displays", "firework displays", "cannon demonstrations", "mock battles", "siege demonstrations",
            "flag signaling demonstrations", "town criers", "street performances", "jugglers", "acrobats", "tightrope walking", "theatrical plays", "opera performances", "ballet performances", "music concerts",
            "choir singing", "instrument recitals", "harpsichord playing", "organ playing", "violin duets", "piano concerts", "flute concerts", "trumpet fanfares", "horn calls", "drumming displays",
            "poetry readings", "storytelling", "oratory contests", "debates", "public lectures", "philosophical discussions", "scientific demonstrations", "alchemical demonstrations", "chemistry experiments", "astronomical observations",
            "star gazing nights", "eclipse viewings", "telescope exhibitions", "navigation demonstrations", "cartography exhibitions", "map-making displays", "engineering demonstrations", "bridge building exhibitions", "watermill displays", "windmill demonstrations",
            "printing demonstrations", "book readings", "literary salons", "publishing announcements", "calligraphy demonstrations", "painting exhibitions", "portrait sittings", "still life exhibitions", "landscape painting demonstrations", "sculpture unveiling",
            "bronze casting demonstrations", "marble carving demonstrations", "wood carving exhibitions", "ivory carving displays", "ceramics exhibitions", "pottery throwing", "glass blowing demonstrations", "stained glass work", "mosaic work", "tapestry displays",
            "embroidery demonstrations", "lace-making exhibitions", "needlework exhibitions", "sewing competitions", "dressmaking displays", "hat making demonstrations", "shoe making exhibitions", "leatherworking", "metalworking demonstrations", "goldsmithing displays",
            "silversmithing", "jewelry making", "gem cutting", "coin minting demonstrations", "watchmaking displays", "instrument making", "furniture making", "cabinet making", "tool demonstrations", "clock exhibitions",
            "map reading competitions", "navigation races", "astronomy lectures", "mathematics competitions", "rhetoric contests", "memory competitions", "chess matches", "backgammon games", "card games", "dice games",
            "marble games", "ring tossing", "hoop rolling", "quoit throwing", "bocce", "bowling alleys", "skittles", "wrestling matches", "boxing matches", "gladiator reenactments",
            "mock naval battles", "pirate reenactments", "castle sieges", "siege engine demonstrations", "cannon firing", "archery tournaments", "marksmanship contests", "rifle demonstrations", "pistol shooting contests", "hunting dog displays",
            "falconry demonstrations", "horse riding displays", "dressage exhibitions", "high jump riding", "vaulting displays", "equestrian games", "cavalry drills", "military parades", "town festivals", "harvest festivals",
            "maypole dancing", "folk dancing", "courtly dances", "minuet performances", "quadrille", "contradance", "country dance", "play acting", "street theatre", "puppet shows",
            "shadow plays", "balloon demonstrations", "fire juggling", "knife throwing", "ax throwing", "sword swallowing", "tightrope acts", "acrobatics", "gymnastics", "fencing exhibitions",
            "sword drills", "target practice", "drill exercises", "military reviews", "militia musters", "parades of regiments", "flag displays", "cavalry charges", "horse parades", "town criers performances",
            "public speeches", "proclamations", "town hall meetings", "judicial proceedings", "trials", "public punishments", "pillory displays", "branding demonstrations", "fines reading", "decrees announcement",
            "royal processions", "coronations", "crowning ceremonies", "knighting ceremonies", "royal entries", "feasts", "banquets", "wine tastings", "beer tastings", "brewery exhibitions",
            "distillery exhibitions", "cider pressing", "vineyard tours", "winemaking displays", "market fairs", "craft fairs", "trade fairs", "agricultural fairs", "livestock exhibitions", "horse fairs",
            "cattle shows", "sheep shearing displays", "pig shows", "goat exhibitions", "dairy competitions", "cheese tastings", "butter demonstrations", "honey displays", "beekeeping exhibitions", "apiculture contests",
            "garden tours", "botanical displays", "plant exhibitions", "flower shows", "herbal demonstrations", "vineyard displays", "tree planting ceremonies", "forest tours", "woodcutting demonstrations", "timber measurements",
            "carpentry contests", "masonry exhibitions", "bricklaying demonstrations", "roofing demonstrations", "plastering displays", "painting competitions", "fresco painting", "trompe l'oeil", "illusionary painting", "portrait competitions",
            "self-portrait exhibitions", "landscape painting contests", "still life painting", "animal painting", "bird painting", "marine painting", "battle scene painting", "historical painting", "religious painting", "mythological painting",
            "miniature painting", "illuminated manuscripts", "calligraphy exhibitions", "poetry readings", "storytelling", "oratory competitions", "debate contests", "public lectures", "scientific experiments", "chemistry demonstrations",
            "alchemy demonstrations", "astronomy nights", "star charting", "navigation contests", "cartography exhibitions", "map drawing contests", "engineering displays", "bridge building", "water wheel demonstrations", "windmill operations",
            "printing press demonstrations", "bookbinding exhibitions", "letterpress displays", "coin minting", "watchmaking demonstrations", "clock exhibitions", "mechanical automata displays", "gearwork demonstrations", "puzzle solving competitions", "board games",
            "chess tournaments", "backgammon tournaments", "card games", "dice games", "marble games", "ring toss", "hoop rolling", "quoit throwing", "bocce", "skittles",
            "folk music performances", "lute playing", "harpsichord concerts", "organ recitals", "violin concerts", "flute concerts", "trumpet fanfares", "horn calls", "drumming", "choral singing",
            "opera performances", "theatre plays", "ballet performances", "masque performances", "court theatricals", "street performances", "puppet shows", "shadow plays", "acrobatics", "tightrope walking",
            "juggling", "knife throwing", "fire juggling", "sword swallowing", "gymnastics", "mock battles", "reenactments", "historical pageants", "town celebrations", "harvest celebrations",
            "maypole dances", "folk dances", "country dances", "minuet", "quadrille", "contradance", "ballroom dances", "court dances", "festivals", "parades"
        ] #330
        x=randint(0,2)
        o=randint(0,3)
        if o>1 or not injection_activated:
            if x==2:
                cheer=cheers[randint(0,len(cheers)-1)]
            else:
                cheer=""
        else:
            if o==1:
                cheer=dad["Routine"]["Support"]
            else:
                cheer=mom["Routine"]["Support"]
        
        
        character_code["Routine"]["Support"]=cheer

        enjoyable_weathers = [
            "sunny", "clear skies", "warm", "mild", "cool", "crisp", "breezy", "gentle wind", "light drizzle", "soft rain",
            "gentle snow", "fresh snowfall", "first frost", "spring bloom", "autumn leaves", "golden hour sun", "sunset glow", "sunrise glow", "partly cloudy", "scattered clouds",
            "calm evening", "calm morning", "light fog", "misty", "after rain freshness", "dew-covered morning", "soft hail", "light flurries", "pleasant humidity", "refreshing breeze"
        ]
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            weather_fav= enjoyable_weathers[randint(0,29)]
        else:
            if o==1:
                weather_fav=dad["Tastes"]["Weather"]
            else:
                weather_fav=mom["Tastes"]["Weather"]
        
        
        character_code["Tastes"]["Weather"]=weather_fav

        music_tastes = [
            "allemande", "courante", "sarabande", "gigue", "menuet", "bourrée", "passepied", "polonaise", "chaconne", "gavotte",
            "prelude", "fugue", "toccata", "aria", "recitative", "overture", "sinfonia", "concerto grosso", "solo concerto", "cantata",
            "oratorio", "mass", "motet", "chorale", "dance suite", "keyboard suite", "string quartet", "trio sonata", "violin sonata", "flute sonata",
            "oboe sonata", "recorder sonata", "bassoon sonata", "horn concerto", "trumpet concerto", "viola concerto", "cello concerto", "double concerto", "concertino", "sinfonietta",
            "symphony", "opera seria", "opera buffa", "dramma per musica", "pastoral opera", "cantata da camera", "cantata da chiesa", "lament", "fantasie", "capriccio",
            "caprice", "rondo", "binary form", "ternary form", "da capo aria", "minuet and trio", "allegro", "adagio", "andante", "largo",
            "presto", "vivace", "moderato", "grave", "siciliana", "basso continuo", "figured bass", "orchestral suite", "chamber music", "solo keyboard",
            "harpsichord sonata", "clavichord sonata", "organ prelude", "organ fugue", "fantasia", "air", "galliard", "pavane", "tarantella", "passacaglia",
            "ciaccona", "barcarolle", "fandango", "alleluia", "hymn", "litany", "magnificat", "psalm setting", "motivic variation", "theme and variations",
            "canon", "round", "choral anthem", "canzona", "ricercar", "sonata da camera", "sonata da chiesa", "sinfonia concertante", "concertante movement", "prelude and fugue",
            "overture and aria", "secco recitative", "accompanied recitative", "air with variations", "lamentation", "dance movement", "pastoral symphony", "symphonic suite", "opera overture", "orchestral introduction"
        ] #110
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            music_taste=music_tastes[randint(0,109)]
        else:
            if o==1:
                music_taste=dad["Tastes"]["Music"]
            else:
                music_taste=mom["Tastes"]["Music"]
        
        character_code["Tastes"]["Music"]=music_taste

        color_combinations = [
            "red and gold", "blue and silver", "green and gold", "purple and silver", "pink and white", "black and gold", "white and gold", "navy and cream", "maroon and gold", "emerald and cream",
            "turquoise and gold", "lavender and silver", "peach and cream", "coral and white", "teal and gold", "royal blue and white", "forest green and gold", "burgundy and cream", "mustard and navy", "ivory and chocolate",
            "cherry red and white", "sky blue and pink", "mint and white", "sapphire and gold", "amethyst and cream", "rose and ivory", "olive and beige", "copper and teal", "bronze and navy", "charcoal and silver",
            "cerulean and white", "crimson and black", "fuchsia and silver", "magenta and cream", "lime and navy", "chartreuse and brown", "khaki and white", "indigo and silver", "pearl and teal", "goldenrod and white",
            "rosewood and cream", "apricot and white", "cinnamon and ivory", "plum and silver", "eggplant and gold", "olive green and cream", "pine and beige", "azure and gold", "sienna and cream", "ruby and white",
            "topaz and navy", "turquoise and cream", "cerise and gold", "melon and white", "mint green and silver", "sand and ivory", "ivory and emerald", "teal and cream", "lavender and white", "violet and gold",
            "amber and navy", "rose pink and silver", "periwinkle and cream", "cobalt and white", "lemon and navy", "sunflower and cream", "tangerine and white", "marigold and cream", "jade and gold", "forest and ivory",
            "olive and navy", "copper and cream", "bronze and white", "taupe and gold", "charcoal and ivory", "powder blue and white", "sky and coral", "blush and cream", "peach and gold", "rust and cream",
            "cherry and cream", "cranberry and ivory", "raspberry and gold", "mulberry and cream", "indigo and cream", "royal purple and white", "amethyst and silver", "peridot and white", "emerald and black", "mint and gold",
            "sage and cream", "kelly green and white", "pine and gold", "hunter green and ivory", "seafoam and silver", "teal and coral", "turquoise and pink", "aqua and gold", "cobalt and cream", "navy and silver",
            "denim and ivory", "royal blue and gold", "sky blue and cream", "azure and white", "sapphire and ivory", "lapis and gold", "cerulean and cream", "blue gray and white", "steel blue and silver", "powder blue and gold",
            "baby blue and white", "ice blue and cream", "lavender and gold", "lilac and cream", "violet and ivory", "plum and white", "grape and silver", "orchid and cream", "mauve and ivory", "amethyst and cream",
            "magenta and white", "fuchsia and gold", "rose and silver", "pink and gold", "blush and ivory", "peach and pink", "coral and cream", "salmon and white", "apricot and gold", "tangerine and ivory",
            "orange and cream", "pumpkin and white", "rust and ivory", "copper and gold", "bronze and cream", "goldenrod and ivory", "yellow and white", "lemon and cream", "mustard and gold", "honey and ivory",
            "lime and white", "chartreuse and cream", "olive and gold", "forest green and ivory", "emerald and cream", "jade and silver", "mint and ivory", "sea green and cream", "teal and white", "aqua and cream",
            "turquoise and ivory", "peacock and gold", "navy and cream", "denim and white", "cobalt and gold", "royal blue and ivory", "sky blue and navy", "powder blue and silver", "baby blue and gold", "ice blue and white",
            "charcoal and gold", "gray and silver", "slate and ivory", "pewter and cream", "ash and white", "smoke and silver", "stone and ivory", "taupe and white", "beige and cream", "ivory and gold",
            "white and silver", "black and silver", "charcoal and white", "jet black and gold", "midnight and silver", "ebony and cream", "maroon and ivory", "burgundy and gold", "wine and cream", "cranberry and silver",
            "cherry and gold", "rosewood and ivory", "plum and cream", "eggplant and silver", "grape and cream", "violet and silver", "orchid and ivory", "lavender and cream", "lilac and silver", "periwinkle and white",
            "peach and lavender", "apricot and pink", "coral and fuchsia", "salmon and rose", "blush and gold", "magenta and cream", "pink and ivory", "rose and white", "carnation and cream", "tulip and ivory",
            "sunflower and gold", "lemon and ivory", "butter and cream", "honey and gold", "gold and white", "amber and ivory", "topaz and cream", "amber and silver", "citrine and white", "yellow and gold",
            "lime and ivory", "chartreuse and gold", "mint and silver", "sage and ivory", "olive and cream", "forest and gold", "emerald and ivory", "jade and cream", "teal and silver", "aqua and ivory",
            "turquoise and gold", "sky and white", "azure and ivory", "cerulean and silver", "sapphire and cream", "royal blue and white", "cobalt and ivory", "denim and gold", "navy and ivory", "midnight and gold",
            "charcoal and ivory", "gray and gold", "slate and cream", "pewter and gold", "smoke and ivory", "ash and gold", "ivory and cream", "white and gold", "black and ivory", "jet and gold",
            "maroon and silver", "burgundy and cream", "wine and gold", "cranberry and ivory", "cherry and silver", "rosewood and gold", "plum and ivory", "eggplant and gold", "grape and ivory", "violet and cream",
            "lavender and silver", "lilac and ivory", "periwinkle and cream", "orchid and gold", "peach and ivory", "apricot and cream", "coral and ivory", "salmon and silver", "blush and cream", "magenta and gold",
            "pink and cream", "rose and gold", "carnation and silver", "tulip and cream", "sunflower and cream", "lemon and silver", "butter and ivory", "honey and cream", "amber and gold", "topaz and ivory",
            "citrine and cream", "goldenrod and silver", "yellow and ivory", "lime and cream", "chartreuse and silver", "mint and gold", "sage and cream", "olive and gold", "forest and cream", "emerald and gold",
            "jade and ivory", "teal and gold", "aqua and silver", "turquoise and cream", "sky and ivory", "azure and gold", "cerulean and cream", "sapphire and silver", "royal blue and cream", "cobalt and silver",
            "denim and ivory", "navy and gold", "midnight and silver", "charcoal and silver", "gray and ivory", "slate and gold", "pewter and cream", "smoke and gold", "ash and ivory", "ivory and silver"
        ] #300
        color_taste=color_combinations[randint(0,299)]

        story_genres = [
            "adventure", "romance", "historical fiction", "gothic", "tragedy", "comedy", "satire", "epistolary novel", "pastoral", "bildungsroman",
            "moral tale", "allegory", "mythological", "fairy tale", "folk tale", "legend", "fable", "horror", "supernatural", "ghost story",
            "crime", "detective story", "mystery", "maritime adventure", "pirate tale", "courtly romance", "chivalric romance", "heroic epic", "satirical comedy", "picaresque novel",
            "domestic fiction", "sensibility fiction", "novel of manners", "philosophical novel", "romantic tragedy", "comic opera story", "tragicomedy", "drama", "historical romance", "war story",
            "political allegory", "religious allegory", "didactic story", "quest story", "exploration tale", "travel narrative", "colonial tale", "captivity narrative", "adventure at sea", "explorer's diary",
            "shipwreck tale", "journey narrative", "pastoral romance", "country life story", "aristocratic tale", "court intrigue", "dueling tale", "heroic tale", "war epic", "legendary biography",
            "satirical novel", "comic novel", "trickster tale", "moral fable", "animal fable", "political satire", "social satire", "comic verse", "verse romance", "epic poem",
            "mock epic", "romantic comedy", "tragic romance", "heroine's tale", "heroic romance", "adventure romance", "travel romance", "marriage plot", "courtly intrigue", "narrative poem",
            "historical legend", "folk legend", "urban tale", "rural tale", "country tale", "sea tale", "pirate adventure", "smuggler tale", "high seas adventure", "voyage narrative",
            "ship's log", "epistolary romance", "letter tale", "moral allegory", "religious tale", "hagiography", "didactic romance", "educational tale", "romantic adventure", "tragic epic",
            "comic epic", "picaresque adventure", "social novel", "domestic tale", "household story", "family saga", "childhood tale", "orphan story", "coming-of-age tale", "mystical tale",
            "magical tale", "enchanted tale", "fairy romance", "fantastical tale", "mythical tale", "hero's journey", "warrior tale", "knight's adventure", "duel story", "court romance",
            "royal intrigue", "political intrigue", "conspiracy story", "espionage tale", "secret society story", "masked ball tale", "adventure with treasure", "quest for gold", "pirate treasure story", "buried treasure tale",
            "shipwreck adventure", "lost city story", "exploration of new lands", "colonial adventure", "adventure in colonies", "captain's log", "sea captain's tale", "maritime exploration", "voyage of discovery", "adventure in exotic lands",
            "oriental tale", "far east tale", "east india tale", "persian tale", "arabian tale", "ottoman tale", "barbarian tale", "tribal adventure", "frontier tale", "wild west tale",
            "settler story", "colonial life story", "missionary tale", "pilgrim tale", "native encounter story", "adventure with natives", "exploration of islands", "pirate encounter", "slave narrative", "plantation tale",
            "adventure with animals", "talking animal story", "animal hero tale", "wildlife adventure", "beast fable", "enchanted forest tale", "mythical creature story", "dragon tale", "unicorn tale", "griffin story",
            "mermaid tale", "siren story", "ghostly adventure", "haunted house story", "phantom tale", "vampire tale", "witchcraft story", "wizard tale", "sorcery tale", "alchemical tale",
            "scientific tale", "natural philosophy story", "astronomy tale", "chemistry adventure", "medicine tale", "exploration of science", "inventor story", "mechanical tale", "engineering tale", "clockmaker story",
            "architectural tale", "building adventure", "gardening tale", "botanical story", "herbal tale", "plant collection story", "zoological tale", "exotic animal story", "travel journal", "adventure diary",
            "mariner's tale", "seafarer's story", "voyage memoir", "adventure memoir", "historical biography", "royal biography", "noble biography", "explorer biography", "scientist biography", "artist biography",
            "musician biography", "composer story", "poet's tale", "literary tale", "novelist's story", "letter collection", "memoir", "personal diary", "family memoir", "chronicle",
            "annal", "historical record", "historical account", "chronological tale", "epic chronicle", "legendary epic", "folk epic", "heroic epic", "war chronicle", "battle tale"
        ] #230
        
        o=randint(0,3)
        if o>1 or not injection_activated:
            story_taste= story_genres[randint(0,229)]
        else:
            if o==1:
                story_taste=dad["Tastes"]["Story"]
            else:
                story_taste=mom["Tastes"]["Story"]
        
        character_code["Tastes"]["Story"]=story_taste

        f_sex_tastes= [
            "tall", "short", "muscular", "slim", "athletic", "stocky", "broad-shouldered", "narrow-shouldered", "strong jawline", "round face",
            "angular face", "high cheekbones", "dimples", "cleft chin", "bushy eyebrows", "arched eyebrows", "thick hair", "thin hair", "curly hair", "straight hair",
            "wavy hair", "dark hair", "light hair", "blond", "brunette", "redhead", "salt-and-pepper hair", "beard", "mustache",
            "clean-shaven", "sideburns", "full beard", "goatee", "stubble", "piercing eyes", "soft eyes", "dark eyes", "light eyes", "blue eyes",
            "green eyes", "brown eyes", "hazel eyes", "gray eyes", "almond-shaped eyes", "round eyes", "deep-set eyes", "wide-set eyes", "narrow-set eyes", "long eyelashes",
            "thick eyelashes", "broad nose", "narrow nose", "straight nose", "aquiline nose", "button nose", "prominent nose", "small ears", "large ears", "attached earlobes",
            "detached earlobes", "full lips", "thin lips", "rosy lips", "pale lips", "sharp features", "soft features", "youthful face", "mature face", "freckles",
            "smooth skin", "rough skin", "tanned skin", "fair skin", "olive skin", "dark complexion", "pale complexion", "hairy chest", "smooth chest", "tattoos",
            "piercings", "long neck", "short neck", "broad chest", "narrow chest", "defined abs", "soft abs", "muscular arms", "slender arms", "strong hands", "delicate hands",
            "long fingers", "short fingers", "calloused hands", "smooth hands", "large hands", "small hands", "strong legs", "slender legs", "muscular thighs", "slim thighs",
            "broad hips", "narrow hips", "wide shoulders", "narrow shoulders", "strong back", "flexible back", "tall stature", "short stature", "confident posture", "slouched posture",
            "graceful movement", "awkward movement", "energetic gait", "slow gait", "light step", "heavy step", "balanced posture", "lean frame", "broad frame", "petite frame",
            "athletic build", "stocky build", "robust", "delicate", "handsome", "attractive", "charismatic", "charming", "magnetic personality", "friendly demeanor",
            "kind eyes", "warm smile", "mischievous grin", "serious expression", "stoic expression", "expressive face", "playful face", "youthful appearance", "mature appearance", "aged gracefully",
            "fit", "healthy", "robust health", "gentlemanly", "noble-looking", "regal posture", "rugged", "adventurous", "intellectual look", "scholarly appearance",
            "artistic vibe", "creative aura", "musical talent", "literary aura", "poetic charm", "humorous", "witty", "sarcastic", "dry humor", "warmhearted",
            "compassionate", "empathetic", "strong-willed", "determined", "independent", "responsible", "reliable", "trustworthy", "loyal", "devoted",
            "protective", "gentle", "romantic", "affectionate", "passionate", "ardent", "intense", "calm", "peaceful", "serene",
            "confident", "self-assured", "ambitious", "driven", "motivated", "curious", "intelligent", "knowledgeable", "wise", "thoughtful",
            "insightful", "observant", "attentive", "considerate", "polite", "chivalrous", "respectful", "honorable", "ethical", "moral",
            "fun-loving", "playful", "adventurous spirit", "spontaneous", "courageous", "brave", "fearless", "bold", "daring", "innovative",
            "original", "creative", "visionary", "practical", "organized", "meticulous", "detailed", "efficient", "disciplined", "persistent",
            "patient", "calm under pressure", "resilient", "adaptable", "flexible", "open-minded", "tolerant", "accepting", "generous", "charitable",
            "altruistic", "helpful", "supportive", "encouraging", "friendly", "sociable", "gregarious", "welcoming", "approachable", "humble",
            "modest", "unassuming", "reserved", "introverted", "extroverted", "observant listener", "articulate", "eloquent", "expressive", "persuasive",
            "motivating", "inspiring", "energetic", "lively", "dynamic", "enthusiastic", "passionate about ideas", "passionate about people", "curious mind", "inquiring",
            "innovative thinker", "visionary", "creative problem solver", "strategic thinker", "tactical", "planner", "leader", "follower", "team player", "collaborative",
            "cooperative", "independent thinker", "free-spirited", "rebel", "rule-follower", "law-abiding", "adventurous traveler", "worldly", "cultured", "refined",
            "sophisticated", "polished", "well-mannered", "eloquent speaker", "storyteller", "listener", "observer", "dreamer", "optimistic", "pessimistic",
            "realistic", "pragmatic", "idealistic", "romantic soul", "sentimental", "sensitive", "intuitive", "analytical", "logical", "rational",
            "creative artist", "musician", "poet", "writer", "scholar", "thinker", "philosopher", "scientist", "inventor", "engineer",
            "explorer", "adventurer", "athlete", "fighter", "warrior", "strategist", "navigator", "hunter", "fisher", "gardener",
            "farmer", "artisan", "craftsman", "blacksmith", "weaver", "carpenter", "painter", "sculptor", "architect", "designer",
            "chef", "baker", "storyteller", "teacher", "mentor", "guide", "advisor", "counselor", "medic", "healer",
            "spiritual", "religious", "mystical", "philosophical", "wise beyond years", "young-looking", "experienced", "worldly-wise", "naive", "innocent",
            "playful spirit", "childlike", "mature-minded", "responsible adult", "leader-like", "commander", "organizer", "planner", "dreamer", "visionary thinker"
        ] #360
        m_sex_tastes = [
            "tall", "short", "slim", "athletic", "curvy", "petite", "broad-shouldered", "narrow-shouldered", "long hair", "short hair",
            "curly hair", "straight hair", "wavy hair", "blond hair", "brunette", "red hair", "dark hair", "light hair", "salt-and-pepper hair", "freckles",
            "smooth skin", "tanned skin", "fair skin", "olive skin", "dark complexion", "rosy cheeks", "dimples", "full lips", "thin lips", "pouty lips",
            "round face", "oval face", "angular face", "heart-shaped face", "high cheekbones", "small nose", "straight nose", "button nose", "aquiline nose", "wide nose",
            "large eyes", "small eyes", "almond-shaped eyes", "round eyes", "bright eyes", "dark eyes", "light eyes", "blue eyes", "green eyes", "brown eyes",
            "hazel eyes", "gray eyes", "long eyelashes", "thick eyelashes", "arched eyebrows", "straight eyebrows", "bushy eyebrows", "thin eyebrows", "long neck", "short neck",
            "delicate hands", "strong hands", "long fingers", "short fingers", "slender arms", "muscular arms", "toned legs", "slim legs", "strong legs", "graceful posture",
            "elegant movement", "confident walk", "light step", "playful walk", "agile", "flexible", "athletic build", "soft build", "petite frame", "curvy figure",
            "youthful appearance", "mature appearance", "aged gracefully", "gentle demeanor", "kind eyes", "warm smile", "mischievous grin", "serious expression", "stoic expression", "expressive face",
            "playful face", "confident attitude", "shy", "reserved", "outgoing", "friendly", "sociable", "gregarious", "approachable", "welcoming",
            "humorous", "witty", "sarcastic", "dry humor", "warmhearted", "compassionate", "empathetic", "strong-willed", "determined", "independent",
            "responsible", "reliable", "trustworthy", "loyal", "devoted", "protective", "gentle", "romantic", "affectionate", "passionate",
            "intense", "calm", "peaceful", "serene", "confident", "self-assured", "ambitious", "driven", "motivated", "curious",
            "intelligent", "knowledgeable", "wise", "thoughtful", "insightful", "observant", "attentive", "considerate", "polite", "charming",
            "graceful", "poised", "artistic", "creative", "musical", "literary", "poetic", "inspiring", "adventurous", "daring",
            "brave", "bold", "courageous", "energetic", "dynamic", "enthusiastic", "passionate about ideas", "passionate about people", "inquisitive", "innovative",
            "original", "visionary", "practical", "organized", "meticulous", "detailed", "efficient", "disciplined", "persistent", "patient",
            "resilient", "adaptable", "flexible", "open-minded", "tolerant", "accepting", "generous", "charitable", "altruistic", "helpful",
            "supportive", "encouraging", "friendly", "sociable", "gregarious", "welcoming", "approachable", "humble", "modest", "unassuming",
            "reserved", "introverted", "extroverted", "observer", "listener", "articulate", "eloquent", "expressive", "persuasive", "motivating",
            "inspiring", "energetic", "lively", "dynamic", "enthusiastic", "curious mind", "inquiring", "strategic thinker", "creative problem solver", "dreamer",
            "optimistic", "pessimistic", "realistic", "pragmatic", "idealistic", "romantic soul", "sentimental", "sensitive", "intuitive", "analytical",
            "logical", "rational", "scholarly", "philosophical", "scientific", "inventive", "engineer-minded", "explorer", "adventurer", "athlete",
            "fighter", "warrior", "strategist", "navigator", "hunter", "gardener", "farmer", "artisan", "craftsman", "weaver",
            "carpenter", "painter", "sculptor", "architect", "designer", "chef", "baker", "storyteller", "teacher", "mentor",
            "guide", "advisor", "counselor", "healer", "spiritual", "religious", "mystical", "wise beyond years", "young-looking", "experienced",
            "worldly-wise", "naive", "innocent", "playful spirit", "childlike", "mature-minded", "responsible adult", "leader-like", "organizer", "planner",
            "visionary thinker", "free-spirited", "rebel", "rule-follower", "law-abiding", "cultured", "refined", "sophisticated", "polished", "well-mannered",
            "eloquent speaker", "storyteller", "listener", "observer", "dreamer", "optimistic outlook", "romantic", "affectionate", "caring", "gentle",
            "compassionate nature", "thoughtful gestures", "considerate behavior", "loyal companion", "devoted partner", "protective", "strong sense of duty", "honest", "trustworthy", "reliable",
            "adventurous spirit", "curious mind", "creative thinker", "intellectual", "inspiring presence", "energetic personality", "dynamic character", "enthusiastic", "passionate", "empathetic",
            "understanding", "forgiving", "patient", "resilient", "adaptable", "flexible", "open-minded", "generous", "charitable", "humble",
            "modest", "selfless", "supportive", "encouraging", "friendly", "gregarious", "approachable", "welcoming", "fun-loving", "playful",
            "romantic thinker", "artistic soul", "musical talent", "literary mind", "poetic nature", "scholarly", "philosophical", "scientific curiosity", "adventurer", "explorer"
        ] #340
        if gender==f:
            sex_taste= [f_sex_tastes[randint(0,359)],"Men"]
        else:
            sex_taste= [m_sex_tastes[randint(0,339)],"Women"]
        o=randint(0,3)
        if o<=1 and injection_activated:
            if Geno=="He":
                sex_taste= dad["Tastes"]["Sexual"]
            else:
                sex_taste= mom["Tastes"]["Sexual"]
        
        character_code["Tastes"]["Sexual"]=sex_taste
        pet_tastes = [
            "playful", "affectionate", "loyal", "protective", "calm", "energetic", "quiet", "friendly", "gentle", "curious",
            "intelligent", "obedient", "social", "independent", "cuddly", "alert", "watchful", "adventurous", "mischievous", "fun-loving",
            "sweet-natured", "patient", "sensitive", "shy", "confident", "brave", "fearless", "adaptable", "responsive", "expressive",
            "vocal", "observant", "considerate", "polite", "charming", "graceful", "poised", "artistic", "creative", "musical",
            "literary", "poetic", "inspiring", "daring", "bold", "courageous", "enthusiastic", "curious-minded", "innovative", "original",
            "visionary", "practical", "organized", "meticulous", "efficient", "disciplined", "persistent", "resilient", "flexible", "tolerant",
            "accepting", "generous", "charitable", "altruistic", "helpful", "supportive", "encouraging", "gregarious", "approachable", "humble",
            "modest", "unassuming", "introverted", "extroverted", "articulate", "eloquent", "playful-spirited", "optimistic", "pessimistic", "realistic",
            "pragmatic", "idealistic", "romantic", "sentimental", "intuitive", "analytical", "logical", "rational", "scholarly", "philosophical",
            "scientific", "inventive", "explorative", "athletic", "flexible-bodied", "adventurous-spirited", "energetic-bodied", "dynamic", "affectionate-minded", "fun-loving-minded",
            "patient-tempered", "alert-minded", "watchful-eyed", "obedient-minded", "curious-minded", "playful-minded", "gentle-tempered", "calm-minded", "friendly-minded", "sociable-minded",
            "independent-minded", "loyal-minded", "protective-minded", "tolerant-minded", "accepting-minded", "generous-hearted", "charitable-minded", "supportive-minded", "encouraging-minded", "humble-minded",
            "modest-minded", "unassuming-minded", "observant-minded", "expressive-minded", "vocal-minded", "adaptable-minded", "innovative-minded", "creative-minded", "energetic-minded", "enthusiastic-minded",
            "confident-minded", "brave-hearted", "fearless-minded", "curious-eyed", "gentle-hearted", "affectionate-hearted", "loyal-hearted", "playful-hearted", "friendly-hearted", "sociable-hearted",
            "sweet-tempered", "mischievous-minded", "fun-spirited", "patient-minded", "obedient-hearted", "responsive-minded", "artistic-minded", "musical-minded", "literary-minded", "poetic-minded",
            "inspiring-minded", "daring-minded", "bold-hearted", "courageous-hearted", "enthusiastic-hearted", "optimistic-minded", "pragmatic-minded", "romantic-hearted", "sentimental-minded", "intuitive-minded",
            "analytical-minded", "logical-minded", "rational-minded", "scholarly-minded", "philosophical-minded", "scientific-minded", "inventive-minded", "explorative-minded", "athletic-minded", "dynamic-minded"
        ] #170
        pet_taste=pet_tastes[randint(0,169)]
        character_code["Tastes"]["Pet"]=pet_taste
        ## GOALS
        m_kid_fantasy= [
            "becoming a pirate king", "finding buried treasure", "sailing to the edge of the world", "owning a pet dragon", "building a flying machine",
            "traveling to the moon", "meeting a giant", "becoming invisible", "learning to talk to animals", "building a castle",
            "becoming a knight", "owning a magic sword", "finding a secret map", "digging up dinosaur bones", "owning a fleet of ships",
            "becoming a famous explorer", "discovering a lost city", "becoming a wizard", "learning every language in the world", "becoming the strongest man alive",
            "befriending a mermaid", "riding a sea serpent", "flying on a giant bird", "becoming king of an island", "finding Atlantis",
            "becoming a musketeer", "owning a private island", "commanding an army", "owning a pet elephant", "having a magic carpet",
            "finding a genie", "building a time machine", "living in a treehouse fortress", "riding a cloud", "making friends with fairies",
            "fighting a sea monster", "becoming immortal", "turning into an animal", "becoming the smartest person alive", "owning a ship made of gold",
            "finding a waterfall that grants wishes", "becoming a prince", "building the tallest tower in the world", "fighting in a duel", "owning a talking parrot",
            "flying without wings", "living in a volcano", "becoming a gladiator", "owning a magical staff", "riding a giant wolf",
            "digging a tunnel to China", "becoming a famous painter", "inventing a new kind of ship", "owning a kingdom", "living in a palace",
            "finding a cave of crystals", "living with pirates", "fighting a dragon", "making a potion of strength", "commanding storms",
            "owning a magic ring", "riding a unicorn", "living underwater", "finding a hidden treasure chest", "owning a giant library",
            "writing a book of adventures", "becoming a famous swordsman", "owning a fleet of airships", "becoming a knight of the round table", "discovering a continent",
            "becoming a royal guard", "building a shipyard", "making a sword that never breaks", "owning a cloak of invisibility", "becoming a sky pirate",
            "flying a kite into space", "living in a castle in the clouds", "riding a whale", "taming a griffin", "owning a magical horse",
            "turning lead into gold", "becoming a mad scientist", "becoming a famous inventor", "owning a talking cat", "building a maze no one can escape",
            "living in a haunted house", "fighting ghosts", "traveling inside a volcano", "becoming a world traveler", "sailing across every ocean",
            "meeting a king", "meeting a queen", "owning a dragon egg", "building a cannon that shoots lightning", "owning a telescope to see the future",
            "finding a new star", "making a robot servant", "becoming a legendary hunter", "training as a samurai", "owning a ship that can dive underwater",
            "becoming a master thief", "building an underground city", "owning a talking sword", "becoming a champion duelist", "building a raft to sail the world",
            "sneaking into a royal palace", "finding a magical forest", "owning a cloak of feathers", "becoming a hero in a war", "leading a rebellion",
            "discovering a new animal", "teaching animals to fight", "making a potion of invisibility", "building a bridge to the sky", "owning a backpack of endless food",
            "riding a chariot of fire", "finding a way to live forever", "owning a treehouse bigger than a castle", "building a fortress in the mountains", "creating a map of every treasure",
            "training as a knight", "riding into battle", "living as a jungle king", "making a ship fly", "owning a miniature kingdom",
            "finding a city of gold", "taming a sea serpent", "turning into a giant", "shrinking to the size of an ant", "owning a pocket-sized pet dragon",
            "sneaking into a wizard’s tower", "learning spells", "owning an endless bag of gold", "finding a crystal ball", "commanding an army of robots",
            "owning a ship made of glass", "finding a desert oasis", "racing on horseback across the world", "jumping higher than a mountain", "running faster than a cheetah",
            "turning invisible at will", "living as a hermit on a mountain", "finding a city beneath the sea", "owning a bell that controls the weather", "becoming a famous storyteller",
            "building a secret base", "becoming a pirate captain", "owning a musical instrument that controls storms", "building a clock that stops time", "owning a key to another world"
        ] #150
        f_kid_fantasy = [
            "becoming a queen", "owning a castle", "finding a hidden fairy garden", "riding a unicorn", "owning a pet dragon",
            "talking to animals", "finding a magical mirror", "discovering a secret passage", "living in a palace", "becoming a witch",
            "casting powerful spells", "flying on a broomstick", "owning a magic wand", "living in a tower", "being rescued by a knight",
            "rescuing a prince", "living in a fairy tale", "meeting mermaids", "owning a crystal ball", "finding a genie lamp",
            "having a magic carpet", "becoming a princess", "ruling a kingdom", "living in a floating castle", "finding a treasure chest",
            "having a pet phoenix", "flying without wings", "owning a library of spells", "discovering Atlantis", "finding a hidden forest",
            "meeting fairies", "owning a golden crown", "dancing at a royal ball", "learning every language", "living in a crystal palace",
            "finding a city of gold", "owning a secret diary of magic", "becoming invisible", "owning a time-travel locket", "flying with giant birds",
            "training as a healer", "saving a kingdom", "taming a griffin", "becoming a sorceress", "owning an enchanted mirror",
            "making flowers bloom instantly", "turning into a mermaid", "turning into a fairy", "owning a dress that changes colors", "having hair that grows forever",
            "being best friends with a giant", "living in a candy house", "finding a rainbow road", "owning a harp that sings", "writing magical stories",
            "making wishes come true", "having a pocket full of stars", "walking on water", "flying with wings of light", "living in a cottage in the woods",
            "talking to trees", "hearing the voices of animals", "making the wind sing", "commanding the weather", "owning a necklace that grants wishes",
            "living in a house that moves", "having a pet cloud", "riding a dragon", "painting the sky", "owning a dress of moonlight",
            "catching starlight in jars", "sailing a magic ship", "finding a waterfall of jewels", "owning a magical cat", "owning a talking dog",
            "finding a land where toys come alive", "having a garden that talks", "owning a magic feather", "riding a rainbow", "living in a tree palace",
            "finding a door to another world", "making flowers talk", "becoming queen of fairies", "saving a lost prince", "being the heroine of a story",
            "training as a sword fighter", "owning a magical horse", "building a secret hideout", "creating magical potions", "flying inside a bubble",
            "sailing the skies", "having hair that glows", "becoming queen of the ocean", "finding a map to another world", "owning a magical teapot",
            "having an endless wardrobe", "living in a floating garden", "wearing shoes that let you fly", "owning a crown of stars", "being a dragon rider",
            "finding a mountain of candy", "living with forest spirits", "owning an enchanted violin", "wearing a ring of power", "living on a cloud",
            "visiting a palace under the sea", "catching moonbeams", "dancing on stars", "owning a pearl that speaks", "finding a tree that grows jewels",
            "making animals talk", "owning an ice palace", "building a castle made of candy", "finding a dress that grants wishes", "owning a never-ending book",
            "owning shoes that never wear out", "finding a kingdom of glass", "traveling through mirrors", "owning a clock that stops time", "owning a bird that sings secrets",
            "having a pocket of fairy dust", "owning a map of dreams", "riding a giant swan", "wearing a crown that controls seasons", "owning a chest of magic",
            "living in a world of music", "owning a necklace that glows", "being a sky princess", "training dragons", "saving a magical kingdom",
            "owning an enchanted harp", "finding a pearl that heals", "owning a house made of light", "living in a secret valley", "writing a book of spells",
            "finding a path to the moon", "owning a bracelet of power", "making stars fall on command", "owning a forest of talking trees", "finding a magical castle key",
            "living in a tower of glass", "becoming a legendary witch", "owning a dress of fire", "owning a magical compass", "owning a crown of flowers",
            "traveling with fairies", "owning a crystal horse", "owning a ring of invisibility", "owning a lantern of dreams", "being the ruler of a fairy world"
        ] #150
        m_fantasy = [
            "commanding a fleet of ships", "owning a grand estate", "becoming a king", "leading an army to victory", "discovering new lands",
            "owning a treasure chest of gold", "dueling for honor", "winning a royal title", "traveling the world", "owning a vineyard",
            "being immortalized in a statue", "ruling a city", "hunting in vast forests", "owning rare weapons", "becoming a famous explorer",
            "writing legendary journals", "living in a castle", "becoming a knight", "rescuing a princess", "being revered by society",
            "owning a private library", "winning the admiration of peers", "hosting royal banquets", "having a private island", "leading great expeditions",
            "becoming a war hero", "being knighted", "owning exotic animals", "becoming a famous duelist", "living by the sea",
            "owning a fleet of carriages", "becoming a poet-warrior", "owning a crown", "riding the fastest horse", "sailing across oceans",
            "winning a duel", "owning a hunting lodge", "having a secret map", "owning a diamond-encrusted sword", "living as a nobleman",
            "owning a chateau", "being painted as a hero", "receiving endless admiration", "owning a collection of fine wines", "leading a rebellion",
            "becoming a famous adventurer", "owning a hidden fortress", "building a castle", "owning a mountain estate", "finding a city of gold",
            "becoming a legendary general", "writing epic tales", "owning rare jewels", "traveling through deserts", "living among philosophers",
            "discovering secret islands", "commanding respect everywhere", "owning a suit of gold armor", "living forever young", "building a monument",
            "being sung about in ballads", "owning a warship", "becoming a pirate king", "winning secret treasures", "owning a secret underground vault",
            "ruling foreign lands", "having loyal knights", "becoming emperor", "owning priceless relics", "hunting mythical beasts",
            "sailing with a private crew", "owning a throne", "building a secret society", "becoming a master swordsman", "being the best duelist",
            "leading revolutions", "owning hidden maps", "living in eternal glory", "owning a diamond crown", "commanding entire cities",
            "owning a private observatory", "writing his life story", "owning golden armor", "living in a fortress by the sea", "being feared and admired",
            "owning a collection of cannons", "leading knights in battle", "owning a massive library", "living among kings", "receiving endless riches",
            "owning an ivory throne", "building an empire", "owning priceless books", "sailing to unknown continents", "being the strongest warrior",
            "owning exotic spices", "being worshipped like a god", "owning a temple", "leading explorers", "owning a mountain castle",
            "receiving royal medals", "owning a silver sword", "living in a palace of marble", "being crowned by kings", "owning secret codes",
            "winning dangerous duels", "owning endless land", "building a hidden army", "owning a ship of gold", "being known across continents",
            "living as a mysterious nobleman", "owning a chamber of secrets", "owning a desert palace", "writing great philosophy", "owning a pearl-encrusted dagger",
            "being remembered for eternity", "owning rare paintings", "building hidden castles", "leading dangerous hunts", "owning a diamond ring",
            "commanding warriors", "being king of the seas", "owning priceless heirlooms", "living in eternal fame", "owning a fortress in the mountains",
            "building a secret tunnel network", "owning the fastest stallion", "being adored by women", "owning a royal crown", "living like a conqueror",
            "being sung about in taverns", "owning a chest of relics", "building a vast dynasty", "owning golden goblets", "leading raids",
            "owning an enchanted weapon", "being master of strategy", "owning rare manuscripts", "being called a legend", "owning a palace garden",
            "being the strongest knight", "owning a sapphire crown", "commanding entire armies", "living with endless wealth", "owning a jeweled shield",
            "receiving secret admiration", "owning a secret chamber", "being ruler of the seas", "owning a golden crown", "living in a hidden fortress",
            "being celebrated endlessly", "owning rare artifacts", "living in grandeur", "owning the largest estate", "being remembered forever"
        ] #155
        f_fantasy = [
            "living in a grand estate", "attending royal balls", "traveling the world", "receiving secret love letters", "owning a private library",
            "escaping to a secluded cottage", "being serenaded", "sailing on a private ship", "owning rare jewelry", "riding a white horse",
            "having a hidden garden", "being a famous writer", "falling in love with a mysterious stranger", "running away for adventure", "being royalty",
            "owning a vineyard", "living by the ocean", "dancing under the stars", "owning a secret diary", "receiving flowers daily",
            "having a private art studio", "living in a castle tower", "writing poetry", "being painted in a portrait", "visiting exotic lands",
            "living in Paris", "riding in a golden carriage", "having a secret hideaway", "owning a wardrobe of silk gowns", "living with no responsibilities",
            "being rescued by a nobleman", "having a fairy-tale romance", "being envied by peers", "owning rare perfumes", "hosting lavish gatherings",
            "dancing in candlelight", "receiving a marriage proposal", "being adored by many", "traveling to Venice", "learning multiple languages",
            "owning a summer villa", "becoming a queen", "having a secret admirer", "riding through forests", "owning a collection of rare books",
            "living in eternal youth", "escaping societal expectations", "owning a secret garden maze", "being immortalized in art", "having a dramatic love affair",
            "living in a palace", "owning heirloom jewels", "having perfect beauty", "being pursued by suitors", "living in the countryside",
            "having a trusted lady’s maid", "owning fine lace", "traveling by gondola", "receiving royal invitations", "attending masquerade balls",
            "having a private tutor", "becoming a famous singer", "writing letters in secret code", "living a double life", "being mysterious",
            "running away with a lover", "owning a perfumed bath", "having a pet exotic bird", "owning a diamond tiara", "being a muse to an artist",
            "visiting royal courts", "having a dramatic rescue", "wearing the latest fashions", "owning a crystal mirror", "living in luxury",
            "marrying for love", "eloping in secret", "writing passionate letters", "being in a forbidden romance", "receiving family heirlooms",
            "attending secret societies", "owning a collection of fans", "hosting music salons", "being courted by royalty", "living without rules",
            "owning a tower room", "being the center of attention", "living in a chateau", "having a loyal confidant", "collecting exotic fabrics",
            "living among artists", "being painted in secret", "being adored by a poet", "writing novels", "owning a private coach",
            "riding across fields", "being sung about in ballads", "owning a ballroom", "living in a city of romance", "being remembered forever",
            "living as a gypsy", "owning a precious necklace", "having a life of luxury", "owning a hidden staircase", "being swept away by passion",
            "living in a candlelit room", "being a queen’s favorite", "owning a diamond ring", "having the perfect garden", "receiving endless compliments",
            "having a secret tower", "owning a harpsichord", "wearing fine silk", "collecting porcelain", "being a fashion icon",
            "owning a velvet cloak", "being pursued for beauty", "having a dramatic elopement", "living in mystery", "owning a rare gemstone",
            "having a faithful lover", "receiving love poetry", "owning a hand-carved desk", "collecting perfume bottles", "living by a river",
            "being serenaded at night", "owning a chest of letters", "having a portrait gallery", "living in a remote manor", "being a lady of influence",
            "owning a rare diamond", "hosting candlelit dinners", "having a dramatic proposal", "owning a crown", "being admired by society",
            "living in eternal spring", "owning a secret jewel box", "collecting seashells", "owning a golden hand mirror", "living in Parisian salons",
            "being swept off her feet", "owning a lace veil", "having a secret passageway", "being loved by a poet", "owning a personal chapel",
            "living in a romantic novel", "owning a sapphire necklace", "being kissed under moonlight", "living with endless wealth", "owning a rose garden",
            "being sung to sleep", "owning a horse-drawn carriage", "wearing a crown of flowers", "owning a music box", "writing her memoirs",
            "being painted as a goddess", "owning a pearl necklace", "living in an enchanted forest", "being a duchess", "owning a library tower"
        ] #160
        if age<16:
            if gender==m:
                fantasy=m_kid_fantasy[randint(0,149)]
            else:
                fantasy=f_kid_fantasy[randint(0,149)]
        else:
            if gender==m:
                fantasy=m_fantasy[randint(0,154)]
            else:
                fantasy=f_fantasy[randint(0,159)]
        o=randint(0,3)
        if o<=1 and injection_activated:
            if Geno=="He":
                fantasy= dad["Fantasies"][0]
            else:
                fantasy= mom["Fantasies"][0]
        
        
        l_m_projects = [
            "saving money", "building a better home", "repairing a house", "growing a garden", "expanding farmland",
            "learning a new trade", "securing steady work", "raising livestock", "starting a family", "saving for marriage",
            "constructing a shed", "mending fences", "improving soil quality", "digging a well", "storing food for winter",
            "buying more tools", "saving for a horse", "fixing a roof", "stockpiling firewood", "clearing land",
            "paying off debts", "building furniture", "saving for children’s education", "making clothes", "repairing shoes",
            "building a wagon", "saving for medical costs", "strengthening a barn", "collecting seeds", "brewing for winter",
            "expanding fishing efforts", "learning to read", "writing a journal", "building relationships with neighbors", "teaching children skills",
            "hunting for sustenance", "building a smokehouse", "constructing a cellar", "stocking a pantry", "drying herbs",
            "saving for livestock", "constructing fences", "digging irrigation ditches", "learning basic math", "trading for necessities",
            "building storage barrels", "creating a tool collection", "maintaining farmland", "securing a plot of land", "making a family Bible",
            "improving plowing techniques", "constructing a chicken coop", "learning new farming methods", "breeding animals", "saving for a wedding dowry",
            "learning carpentry", "fixing household furniture", "collecting rainwater", "preserving food", "maintaining health",
            "making soap", "making candles", "saving for household goods", "patching clothes", "building a stronger stove",
            "building a loom", "learning sewing", "collecting kindling", "finding better employment", "saving for property",
            "constructing a small shop", "learning basic bookkeeping", "keeping livestock healthy", "saving for tools", "teaching children reading",
            "repairing fishing gear", "building better traps", "saving for clothing", "finding apprenticeship", "clearing forest for farming",
            "digging drainage ditches", "constructing a new roof", "gathering firewood", "saving for trade goods", "learning blacksmith basics",
            "patching roofs", "building a smoke-drying rack", "expanding storage space", "saving for repairs", "preparing for winter",
            "gathering wool", "building fences", "digging a root cellar", "saving for furniture", "stockpiling essentials",
            "repairing wagons", "learning to barter", "building a larger table", "making family heirlooms", "finding steady trade partners",
            "building storm protection", "constructing new windows", "improving livestock pens", "clearing brush", "building bridges over streams",
            "saving to buy seeds", "constructing a wheelbarrow", "digging new wells", "buying storage jars", "collecting herbs",
            "training farm animals", "collecting water", "growing fruit trees", "raising chickens", "digging a larger cellar",
            "building workbenches", "maintaining fishing spots", "improving hunting skills", "repairing leather gear", "saving for books",
            "constructing storage racks", "making baskets", "improving cooking space", "learning bread baking", "building a drying shed",
            "learning milling", "repairing fences", "saving for a new plow", "collecting fabrics", "training children in farming",
            "building a woodshed", "stocking tools", "buying cookware", "constructing a grain bin", "making pottery",
            "drying meat", "building chairs", "repairing a boat", "learning fishing skills", "securing access to water",
            "saving for livestock feed", "constructing a small barn", "repairing farming tools", "saving for home improvements", "making wooden barrels",
            "building a hayloft", "gathering seeds", "breeding stronger animals", "collecting feathers", "improving soil drainage",
            "learning weaving", "saving for cloth", "repairing boots", "building an outdoor oven", "stockpiling herbs",
            "building outdoor furniture", "training horses", "saving for livestock shelters", "building a fireplace", "learning herbal remedies",
            "building better storage", "making quilts", "stocking dried goods", "building more shelves", "preparing for storms",
            "saving for medical herbs", "repairing barn doors", "constructing a workshop", "digging compost pits", "learning to tan leather",
            "patching wooden walls", "saving for carpentry supplies", "making ropes", "learning to spin wool", "building beehives",
            "expanding gardens", "planting orchards", "saving for future generations", "teaching basic trades", "digging ditches",
            "making household furniture", "patching farming gear", "saving for a family heirloom chest", "creating handmade tools", "building water storage",
            "making winter clothing", "learning bread preservation", "training watchdogs", "improving grain storage", "making soap supplies",
            "improving livestock enclosures", "saving for land taxes", "repairing stable roofs", "gathering medicinal herbs", "digging for clay",
            "making clay jars", "saving for candles", "building a fence gate", "building new furniture", "repairing doors",
            "building footbridges", "making homemade ink", "repairing stairs", "constructing benches", "making wooden bowls",
            "building a cradle", "saving for marriage celebrations", "repairing chimneys", "constructing wooden chests", "making firewood bundles",
            "building a spinning wheel", "saving for farm animals", "making handmade baskets", "building a drying rack", "improving grain grinding",
            "digging fish ponds", "learning carpentry joinery", "saving for seed stock", "building grain mills", "making a family nameplate",
            "repairing windows", "building toolboxes", "making a loom shuttle", "constructing wood piles", "saving for trade fairs",
            "building a smokehouse loft", "repairing old fences", "training younger apprentices", "making shoes", "constructing gates",
            "saving for dowries", "building ladders", "repairing wagons wheels", "stocking fishing lines", "making drying nets",
            "constructing hayracks", "saving for a family Bible", "building a grain press", "repairing wagon covers", "constructing a clay oven",
            "making cheese presses", "training dogs", "building flour sifters", "saving for livestock breeding", "constructing a manure pit",
            "repairing farming barns", "learning leatherwork", "building basic farm machinery", "stockpiling winter hay", "making butter churns"
        ] #250
        l_f_projects = [
            "saving money", "building a better home", "repairing a house", "growing a garden", "expanding farmland",
            "learning a new trade", "securing steady work", "raising livestock", "starting a family", "saving for marriage",
            "constructing a shed", "mending fences", "improving soil quality", "digging a well", "storing food for winter",
            "buying more tools", "saving for a horse", "fixing a roof", "stockpiling firewood", "clearing land",
            "paying off debts", "building furniture", "saving for children’s education", "making clothes", "repairing shoes",
            "building a wagon", "saving for medical costs", "strengthening a barn", "collecting seeds", "brewing for winter",
            "expanding fishing efforts", "learning to read", "writing a journal", "building relationships with neighbors", "teaching children skills",
            "hunting for sustenance", "building a smokehouse", "constructing a cellar", "stocking a pantry", "drying herbs",
            "saving for livestock", "constructing fences", "digging irrigation ditches", "learning basic math", "trading for necessities",
            "building storage barrels", "creating a tool collection", "maintaining farmland", "securing a plot of land", "making a family Bible",
            "improving plowing techniques", "constructing a chicken coop", "learning new farming methods", "breeding animals", "saving for a wedding dowry",
            "learning carpentry", "fixing household furniture", "collecting rainwater", "preserving food", "maintaining health",
            "making soap", "making candles", "saving for household goods", "patching clothes", "building a stronger stove",
            "building a loom", "learning sewing", "collecting kindling", "finding better employment", "saving for property",
            "constructing a small shop", "learning basic bookkeeping", "keeping livestock healthy", "saving for tools", "teaching children reading",
            "repairing fishing gear", "building better traps", "saving for clothing", "finding apprenticeship", "clearing forest for farming",
            "digging drainage ditches", "constructing a new roof", "gathering firewood", "saving for trade goods", "learning blacksmith basics",
            "patching roofs", "building a smoke-drying rack", "expanding storage space", "saving for repairs", "preparing for winter",
            "gathering wool", "building fences", "digging a root cellar", "saving for furniture", "stockpiling essentials",
            "repairing wagons", "learning to barter", "building a larger table", "making family heirlooms", "finding steady trade partners",
            "building storm protection", "constructing new windows", "improving livestock pens", "clearing brush", "building bridges over streams",
            "saving to buy seeds", "constructing a wheelbarrow", "digging new wells", "buying storage jars", "collecting herbs",
            "training farm animals", "collecting water", "growing fruit trees", "raising chickens", "digging a larger cellar",
            "building workbenches", "maintaining fishing spots", "improving hunting skills", "repairing leather gear", "saving for books",
            "constructing storage racks", "making baskets", "improving cooking space", "learning bread baking", "building a drying shed",
            "learning milling", "repairing fences", "saving for a new plow", "collecting fabrics", "training children in farming",
            "building a woodshed", "stocking tools", "buying cookware", "constructing a grain bin", "making pottery",
            "drying meat", "building chairs", "repairing a boat", "learning fishing skills", "securing access to water",
            "saving for livestock feed", "constructing a small barn", "repairing farming tools", "saving for home improvements", "making wooden barrels",
            "building a hayloft", "gathering seeds", "breeding stronger animals", "collecting feathers", "improving soil drainage",
            "learning weaving", "saving for cloth", "repairing boots", "building an outdoor oven", "stockpiling herbs",
            "building outdoor furniture", "training horses", "saving for livestock shelters", "building a fireplace", "learning herbal remedies",
            "building better storage", "making quilts", "stocking dried goods", "building more shelves", "preparing for storms",
            "saving for medical herbs", "repairing barn doors", "constructing a workshop", "digging compost pits", "learning to tan leather",
            "patching wooden walls", "saving for carpentry supplies", "making ropes", "learning to spin wool", "building beehives",
            "expanding gardens", "planting orchards", "saving for future generations", "teaching basic trades", "digging ditches",
            "making household furniture", "patching farming gear", "saving for a family heirloom chest", "creating handmade tools", "building water storage",
            "making winter clothing", "learning bread preservation", "training watchdogs", "improving grain storage", "making soap supplies",
            "improving livestock enclosures", "saving for land taxes", "repairing stable roofs", "gathering medicinal herbs", "digging for clay",
            "making clay jars", "saving for candles", "building a fence gate", "building new furniture", "repairing doors",
            "building footbridges", "making homemade ink", "repairing stairs", "constructing benches", "making wooden bowls",
            "building a cradle", "saving for marriage celebrations", "repairing chimneys", "constructing wooden chests", "making firewood bundles",
            "building a spinning wheel", "saving for farm animals", "making handmade baskets", "building a drying rack", "improving grain grinding",
            "digging fish ponds", "learning carpentry joinery", "saving for seed stock", "building grain mills", "making a family nameplate",
            "repairing windows", "building toolboxes", "making a loom shuttle", "constructing wood piles", "saving for trade fairs",
            "building a smokehouse loft", "repairing old fences", "training younger apprentices", "making shoes", "constructing gates",
            "saving for dowries", "building ladders", "repairing wagons wheels", "stocking fishing lines", "making drying nets",
            "constructing hayracks", "saving for a family Bible", "building a grain press", "repairing wagon covers", "constructing a clay oven",
            "making cheese presses", "training dogs", "building flour sifters", "saving for livestock breeding", "constructing a manure pit",
            "repairing farming barns", "learning leatherwork", "building basic farm machinery", "stockpiling winter hay", "making butter churns"
        ] #250
        l_m_k_projects = [
            "learning to read", "learning to write", "learning arithmetic", "training in a trade", "apprenticing with a craftsman",
            "saving money", "building a treehouse", "constructing a simple boat", "making wooden toys", "learning to fish",
            "building traps", "practicing hunting skills", "learning to ride a horse", "training animals", "gathering firewood",
            "helping in the garden", "raising chickens", "learning carpentry basics", "repairing tools", "building simple furniture",
            "drawing maps", "exploring nearby forests", "building forts", "learning to navigate", "collecting interesting stones",
            "building a swing", "keeping a journal", "practicing archery", "making simple clothes", "learning to cook",
            "learning to bake bread", "training with wooden swords", "helping with household chores", "learning to garden", "digging small ditches",
            "repairing fences", "building a shed", "collecting seeds", "raising rabbits", "learning basic first aid",
            "constructing a small cart", "building a sandbox", "making a kite", "learning to swim", "helping with livestock",
            "practicing climbing trees", "collecting herbs", "learning to sew simple patches", "building a lookout post", "crafting toys",
            "making a wooden chest", "learning to tie knots", "practicing whittling", "building a small bridge", "keeping a small pond",
            "raising butterflies", "building a swing set", "making a scarecrow", "practicing storytelling", "drawing pictures",
            "keeping a diary", "building a small fence", "making a small garden plot", "digging a small trench", "repairing shoes",
            "making a small raft", "practicing rowing", "training pets", "learning to mend clothing", "building a birdhouse",
            "collecting feathers", "gathering berries", "making simple toys for siblings", "building a small tree platform", "helping with chores in the barn",
            "collecting firewood for the household", "building small dams in streams", "practicing throwing stones", "learning to craft simple tools", "making small containers",
            "learning to weave baskets", "collecting shells", "building a small windmill", "making a fishing rod", "learning to trap small animals",
            "building small animal pens", "keeping a vegetable patch", "practicing candle making", "learning to butter churn", "helping with soap making",
            "repairing household items", "collecting water", "learning to grind grain", "building small furniture", "practicing painting",
            "learning basic metalwork", "constructing small fences", "making a small garden gate", "practicing whittling figures", "learning to carve wood",
            "constructing a simple pulley", "making small bridges", "helping build chicken coops", "making simple musical instruments", "practicing singing",
            "making simple toys from clay", "collecting wildflowers", "learning to prepare fire pits", "building a small shelter", "learning knots for climbing",
            "practicing hunting small game", "helping with berry gathering", "repairing simple household furniture", "making a small wheelbarrow", "practicing throwing spears",
            "building a small wagon", "digging small ponds", "making a small wind vane", "practicing navigation with maps", "making a small sundial",
            "building a small ladder", "learning to track animals", "keeping a small diary", "learning to make simple traps", "collecting insects",
            "making a small scarecrow", "practicing rope climbing", "building small storage boxes", "learning to build small ovens", "making simple clay pots",
            "practicing painting small figures", "learning to weave small mats", "making simple cloth bags", "constructing a small bridge for pets", "learning to train birds",
            "building small fences for gardens", "practicing whittling small tools", "learning to dig trenches", "building small animal shelters", "making simple wooden toys",
            "collecting stones for construction", "digging small ditches", "building a small lookout tower", "practicing small-scale carpentry", "learning to prepare simple food",
            "making small wooden boxes", "practicing sewing small items", "building a small storage shed", "learning to braid ropes", "constructing small garden trellises",
            "learning to hammer nails", "practicing simple metalworking", "building small rafts", "collecting sticks for building", "making a small cart for toys",
            "practicing drawing maps of nearby areas", "learning to measure land", "building a miniature fence", "practicing sawing wood", "making small walking sticks",
            "helping with animal care", "practicing animal tracking", "building a small pen for chickens", "learning to weave small baskets", "making small tools from stone",
            "constructing a bird feeder", "collecting nuts", "practicing small-scale cooking", "building small ladders", "making small swings",
            "digging small holes for plants", "constructing a small compost area", "learning to mend nets", "practicing climbing small hills", "building a miniature garden"
        ] #175
        l_f_k_projects = [
            "learning to read", "learning to write", "learning arithmetic", "practicing sewing", "making clothes",
            "mending garments", "learning embroidery", "helping with household chores", "cooking simple meals", "baking bread",
            "preparing preserves", "making butter", "churning cream", "making cheese", "tending a small garden",
            "growing vegetables", "collecting herbs", "learning to knit", "making blankets", "weaving small items",
            "learning to spin wool", "helping care for younger siblings", "keeping a diary", "writing letters", "practicing storytelling",
            "making small toys", "building a dollhouse", "learning to make candles", "helping with soap making", "mending household linens",
            "patching quilts", "arranging flowers", "decorating the home", "preparing herbal remedies", "caring for small animals",
            "feeding chickens", "collecting eggs", "learning to braid hair", "making hair ribbons", "painting small objects",
            "drawing pictures", "making simple jewelry", "learning to dance", "practicing singing", "learning simple musical instruments",
            "preparing firewood", "gathering kindling", "learning to make soap lye", "preparing tallow", "sorting seeds",
            "storing grains", "digging small garden beds", "watering plants", "weeding gardens", "constructing small garden fences",
            "helping with berry gathering", "harvesting vegetables", "preserving flowers", "making garlands", "making small baskets",
            "weaving mats", "making simple clay pots", "learning basic painting", "decorating small items", "keeping a small journal",
            "practicing handwriting", "reading aloud to family", "telling family stories", "teaching younger siblings", "practicing household management",
            "preparing simple medicinal poultices", "arranging small feasts", "learning to make ribbons", "making small toys for siblings", "practicing mending shoes",
            "collecting firewood for household", "building small storage boxes", "constructing small garden trellises", "learning to braid ropes", "making simple dolls",
            "sewing small garments", "patching winter clothing", "mending household textiles", "preparing seasonal foods", "storing dried herbs",
            "keeping pantry organized", "sorting and cleaning grains", "preparing small gifts", "making ornaments", "practicing simple weaving",
            "learning to prepare simple teas", "helping with family meals", "making small benches", "constructing small fences", "repairing household tools",
            "practicing candle making", "building small shelves", "learning to grind grain", "helping churn butter", "practicing bread baking",
            "preparing simple desserts", "learning basic herbal remedies", "collecting medicinal plants", "making simple ointments", "helping with laundry",
            "washing blankets", "folding linens neatly", "starching fabrics", "preparing tablecloths", "mending curtains",
            "making small quilts", "repairing damaged clothing", "preparing household decorations", "building small playhouses", "constructing doll furniture",
            "learning basic carpentry", "collecting shells for decoration", "arranging flowers for home", "preparing small animal pens", "raising small animals",
            "feeding rabbits", "feeding goats", "making small water troughs", "digging small ditches for plants", "planting small orchards",
            "learning to braid cords", "making simple hairpins", "preparing clothing for siblings", "helping with seasonal planting", "building small ladders",
            "practicing painting small designs", "drawing maps of surroundings", "learning to measure land", "collecting stones for household use", "making small clay figurines",
            "constructing small storage containers", "helping with barn chores", "repairing simple furniture", "preparing small crafts for sale", "learning to weave small baskets",
            "making small mats", "helping harvest crops", "collecting seeds for next year", "storing winter supplies", "preparing firewood bundles",
            "building small benches for home", "learning to dye fabrics", "repairing household implements", "making small toys from wood", "arranging small family events",
            "preparing simple herbal teas", "keeping small animal records", "tracking household expenses", "learning to spin flax", "practicing knitting mittens",
            "making small bags", "preparing storage jars", "building small birdhouses", "practicing small-scale cooking", "making small pottery items",
            "arranging small gardens", "repairing fences", "constructing small drying racks", "preparing small compost pits", "collecting nuts for winter",
            "teaching younger siblings basic skills", "learning to braid ribbons", "repairing old clothing", "making simple jewelry items", "preparing household soaps",
            "washing and cleaning dishes", "mending broken furniture", "preparing small craft gifts", "practicing storytelling to family", "keeping small household journals",
            "learning to make small ornaments", "collecting herbs for cooking", "building small benches for garden", "repairing small garden tools", "preparing small storage areas",
            "teaching younger girls household skills", "organizing family schedules", "making small mats and cloth items", "helping with seasonal planting", "building simple play structures",
            "collecting firewood for cooking", "preparing food for small family gatherings", "keeping small ponds for animals", "making small animal shelters", "repairing clothing and footwear"
        ] #190
        h_m_projects = [
            "building a grand estate", "expanding land holdings", "creating a private library", "collecting rare books", "commissioning paintings",
            "commissioning sculptures", "building a personal chapel", "funding apprenticeships", "establishing trade ventures", "investing in overseas trade",
            "building stables", "breeding fine horses", "constructing guesthouses", "hosting salons", "maintaining gardens",
            "creating a personal observatory", "commissioning clocks and timepieces", "funding scientific experiments", "building hunting lodges", "constructing a private theater",
            "sponsoring musicians", "commissioning musical compositions", "supporting writers", "organizing hunting parties", "hosting balls",
            "maintaining a fleet of carriages", "funding local infrastructure", "establishing a family tomb or mausoleum", "improving farmland", "cultivating vineyards",
            "building walls and gates for protection", "commissioning maps of lands", "collecting rare coins", "investing in mines", "maintaining private guards",
            "building fountains", "constructing ornamental bridges", "designing private parks", "commissioning tapestries", "creating a personal art gallery",
            "funding universities", "supporting explorers", "sponsoring political candidates", "establishing charitable foundations", "building a library annex",
            "curating natural history collections", "creating a personal armory", "establishing vineyards", "brewing fine wines", "building fountains and ponds",
            "constructing summer houses", "maintaining private chapels", "hosting theatrical performances", "commissioning operas", "maintaining hunting dogs",
            "training falcons", "building winter houses", "collecting exotic animals", "establishing a private zoo", "building terraces and balconies",
            "commissioning chandeliers", "collecting fine porcelain", "hosting feasts", "funding military regiments", "sponsoring art competitions",
            "building gates and fences", "designing private gardens", "creating secret passageways", "commissioning tapestries", "creating libraries of maps",
            "building fountains and waterworks", "commissioning marble statues", "building libraries for heirs", "maintaining guest quarters", "hosting intellectual salons",
            "training private musicians", "commissioning paintings for halls", "creating galleries of portraits", "establishing private schools", "building clock towers",
            "collecting rare minerals", "constructing libraries of manuscripts", "building observatories", "sponsoring voyages", "establishing trade monopolies",
            "commissioning architecture for public spaces", "building walls around estates", "establishing family vaults", "curating collections of antiques", "maintaining fleets of ships",
            "training servants", "funding scientific societies", "hosting diplomatic visits", "commissioning city maps", "building outdoor theaters",
            "curating botanical gardens", "planting orchards", "maintaining hunting grounds", "building bridges on estates", "commissioning jewelry",
            "collecting art from abroad", "establishing wine cellars", "building summer pavilions", "constructing greenhouses", "curating libraries of music",
            "funding artists in residence", "commissioning historical paintings", "organizing tournaments", "funding public monuments", "maintaining private archives",
            "designing palace interiors", "commissioning tapestries for halls", "building private chapels", "creating gardens of exotic plants", "building fountains for courtyards",
            "collecting scientific instruments", "funding exploration", "maintaining stables for rare breeds", "commissioning maps of colonies", "sponsoring theater productions",
            "constructing hunting lodges", "hosting grand balls", "curating sculpture collections", "building orangeries", "establishing private chapels",
            "commissioning family portraits", "collecting rare manuscripts", "maintaining a private chapel choir", "funding medical studies", "hosting private concerts",
            "commissioning public works", "building monumental gates", "designing elaborate gardens", "establishing art academies", "sponsoring civic projects",
            "building bridges across rivers", "constructing decorative ponds", "curating mineral collections", "funding historical research", "building summer villas",
            "maintaining private vineyards", "curating art for heirs", "commissioning tapestries for bedrooms", "building hunting parks", "establishing private schools",
            "collecting exotic plants", "funding expeditions abroad", "commissioning instruments for orchestras", "curating libraries of literature", "constructing observatory towers",
            "designing formal gardens", "establishing estates across provinces", "commissioning maps of estates", "building fountains for private estates", "curating libraries of maps",
            "commissioning statues for gardens", "maintaining private music rooms", "training falcons", "building family mausoleums", "curating botanical specimens",
            "funding artisans", "hosting courtly events", "building private ballrooms", "collecting armor and weapons", "maintaining personal chapels",
            "commissioning works for templees", "establishing private parks", "building bridges across estates", "collecting exotic animals", "commissioning musical instruments",
            "maintaining libraries of manuscripts", "funding operas", "curating collections of rare books", "designing intricate furniture", "building summer houses with terraces",
            "curating art galleries", "commissioning architectural designs", "building private theaters", "funding scientific research", "hosting masquerade balls",
            "constructing decorative gates", "establishing family foundations", "curating collections of natural history", "building observatories for astronomy", "sponsoring expeditions",
            "collecting rare gems", "maintaining private stables", "designing formal parks", "building summer pavilions", "commissioning tapestries of family history",
            "curating botanical gardens", "funding universities", "establishing private libraries", "commissioning portraits of ancestors", "maintaining wine cellars",
            "building ornamental gardens", "hosting hunting parties", "training musicians", "funding historical documentation", "curating collections of art",
            "building fountains for display", "constructing bridges for estates", "establishing private educational institutions", "collecting musical manuscripts", "building ballrooms",
            "maintaining guest houses", "hosting foreign dignitaries", "curating mineral specimens", "commissioning statues for halls", "building chapels for private worship"
        ] #210
        h_f_projects =  [
            "managing the household", "overseeing servants", "decorating the estate", "maintaining gardens", "curating art collections",
            "commissioning tapestries", "hosting salons", "organizing balls", "attending court events", "managing dowries",
            "supervising education of children", "teaching social etiquette", "arranging marriages", "funding charitable works", "writing letters to correspondents",
            "keeping a household diary", "planning seasonal festivals", "designing clothing ensembles", "selecting jewelry", "overseeing food preparation",
            "curating libraries of literature", "funding musical performances", "sponsoring young artists", "overseeing embroidery projects", "training household staff",
            "arranging musical gatherings", "hosting literary discussions", "maintaining social networks", "funding scientific studies", "organizing theatrical performances",
            "curating collections of exotic objects", "collecting rare fabrics", "commissioning portraits", "teaching children music", "managing estates",
            "overseeing livestock care", "building ornamental gardens", "planting orchards", "supervising vineyard production", "managing servants’ training",
            "hosting diplomatic visits", "attending political events", "curating botanical gardens", "maintaining private chapels", "designing interior rooms",
            "commissioning furniture", "collecting rare books", "maintaining wine cellars", "managing household finances", "planning estate renovations",
            "commissioning architecture for estate", "funding charitable foundations", "overseeing kitchen gardens", "preparing ceremonial meals", "supervising laundries",
            "training children in etiquette", "curating collections of jewelry", "organizing hunting parties", "planning garden parties", "sponsoring musical compositions",
            "organizing operas", "managing hunting lodges", "collecting porcelain", "commissioning clocks", "curating art galleries",
            "overseeing estate security", "arranging summer retreats", "designing furniture layouts", "curating miniature gardens", "training young women in arts",
            "commissioning works for templees", "managing dowries for family members", "organizing cultural visits", "hosting fashion displays", "curating costume collections",
            "funding private chapels", "overseeing construction of guesthouses", "organizing balls for society events", "commissioning marble statues", "arranging floral displays",
            "curating exotic plants", "maintaining private orangeries", "hosting literary salons", "teaching music to children", "overseeing estate staff schedules",
            "arranging for tutors", "maintaining library catalogues", "curating manuscripts", "planning garden renovations", "hosting charity events",
            "supervising household renovations", "commissioning portraits for halls", "arranging masquerade balls", "maintaining gardens with fountains", "curating botanical specimens",
            "funding expeditions for art and science", "designing family archives", "overseeing kitchens", "maintaining larders", "curating collections of artifacts",
            "arranging poetry readings", "funding local schools", "hosting dinner parties", "organizing theatrical events", "managing servants’ accommodations",
            "arranging seasonal decorations", "maintaining winter clothing stores", "curating collections of rare fabrics", "commissioning musical instruments", "curating family archives",
            "managing guest accommodations", "organizing diplomatic gatherings", "supervising estate repairs", "curating jewelry collections", "designing gardens for leisure",
            "arranging artistic exhibitions", "teaching household management skills", "funding charitable endowments", "organizing hunting breakfasts", "curating portrait galleries",
            "supervising seasonal festivals", "overseeing embroidery workshops", "curating exotic plant collections", "hosting social visits", "arranging music for private events",
            "maintaining collections of clocks", "supervising tapestry creation", "curating rare manuscripts", "managing household finances meticulously", "hosting book readings",
            "arranging dance lessons", "planning summer excursions", "commissioning architectural embellishments", "organizing painting workshops", "curating sculpture collections",
            "maintaining personal wardrobes", "designing ornamental objects", "arranging family portraits", "overseeing household inventories", "supervising stable maintenance",
            "planning weddings", "curating libraries of poetry", "funding art apprenticeships", "hosting art discussions", "arranging floral arrangements for special occasions",
            "overseeing garden pathways", "supervising household cleaning schedules", "curating exotic animal collections", "designing estate layouts", "organizing musical recitals",
            "managing household textile production", "curating costume designs", "supervising tutors", "planning charitable distributions", "arranging seasonal celebrations",
            "curating personal library", "maintaining collections of silverware", "overseeing kitchen operations", "curating family heirlooms", "arranging carriage displays",
            "designing drawing rooms", "planning music events", "commissioning decorative arts", "curating natural history collections", "supervising estate security",
            "hosting intellectual gatherings", "arranging private chapel services", "curating family treasures", "overseeing estate landscaping", "organizing garden walks",
            "planning formal dinners", "curating musical scores", "funding scientific publications", "organizing cultural visits", "supervising estate expansions",
            "curating porcelain collections", "commissioning paintings for family halls", "arranging theatrical performances for children", "supervising embroidery circles", "maintaining guest quarters",
            "organizing charitable events", "curating exotic jewelry", "planning winter festivals", "maintaining personal wardrobe", "commissioning operas for private events",
            "arranging summer feasts", "supervising kitchen gardens", "curating botanical illustrations", "designing private libraries", "organizing outdoor concerts",
            "managing dowries for daughters", "curating collections of silver", "overseeing estate renovations", "funding local artists", "arranging educational trips for children",
            "curating costume designs for balls", "organizing music rehearsals", "supervising children’s studies", "maintaining family records", "commissioning marble busts",
            "arranging hunting parties for friends", "curating exotic plants for orangeries", "organizing family gatherings", "planning charitable donations", "designing furniture for salons",
            "hosting literary circles", "arranging garden sculptures", "supervising estate staff training", "maintaining wine and spirits collections", "curating personal journals",
            "arranging festivals with neighbors", "commissioning portraits of family members", "supervising domestic apprentices", "curating decorative arts collections", "hosting social tea gatherings",
            "planning formal dances", "designing drawing room layouts", "maintaining personal libraries", "curating music collections", "organizing hunting breakfasts",
            "supervising estate gardeners", "arranging artistic lessons for daughters", "commissioning works of art for salons", "curating family archives", "overseeing seasonal estate preparations"
        ] #225
        h_m_k_projects = [
            "training in fencing", "practicing horsemanship", "learning hunting techniques", "training in archery", "studying strategy games",
            "learning navigation", "training in dueling", "practicing swordsmanship", "learning etiquette", "mastering table manners",
            "studying music", "learning to play instruments", "practicing painting", "studying drawing", "learning calligraphy",
            "studying history", "learning philosophy", "studying languages", "practicing poetry writing", "learning astronomy",
            "training in falconry", "practicing swimming", "training in rowing", "learning map reading", "practicing horseback riding skills",
            "studying geography", "learning to lead small groups", "practicing horseback drills", "learning public speaking", "training in diplomacy",
            "practicing riding in formal attire", "training in etiquette for court", "learning theatrical performance", "practicing acting", "learning basic bookkeeping",
            "training in basic military drills", "studying architecture basics", "learning calligraphy", "practicing drawing landscapes", "learning to design gardens",
            "practicing fencing duels with peers", "studying classical literature", "learning to play chess", "training in horsemanship stunts", "practicing musical composition",
            "learning foreign languages", "practicing map drawing", "studying astronomy charts", "training in hunting small game", "practicing archery competitions",
            "learning etiquette for gatherings", "practicing dance for formal events", "studying rhetoric", "practicing recitation", "learning storytelling",
            "training in horseback jousting", "practicing miniature painting", "learning poetry recitation", "training in military strategy games", "practicing horse care",
            "learning to write letters with style", "studying geography of foreign lands", "practicing leadership in games", "learning to compose music", "practicing sketching portraits",
            "training in sword drills", "practicing riding without saddle", "learning falconry techniques", "practicing gardening skills", "studying heraldry",
            "learning etiquette for royal audiences", "practicing reciting speeches", "training in tactical games", "learning basic carpentry", "practicing decorative arts",
            "studying moral philosophy", "learning the rules of tournaments", "practicing miniature model building", "training in competitive rowing", "learning to ride with lances",
            "practicing fencing with wooden swords", "learning classical myths", "practicing designing small gardens", "studying famous battles", "practicing animal care",
            "learning to maintain horses", "training in courtly dancing", "practicing storytelling for guests", "learning to write poetry", "practicing making miniature sculptures",
            "training in horseback formations", "studying famous explorers", "practicing small-scale architecture", "learning to read maps accurately", "practicing painting landscapes",
            "training in ceremonial drill", "learning etiquette for banquets", "practicing writing letters of introduction", "studying music theory", "practicing instrument tuning",
            "learning proper posture", "training in swordplay etiquette", "practicing fencing against siblings", "studying classical art", "learning to identify plants",
            "practicing drawing city layouts", "training in navigation techniques", "learning to calculate distances", "practicing horseback riding tricks", "studying foreign customs",
            "learning to conduct small ceremonies", "practicing acting in small plays", "training in competitive sports like running", "learning to manage servants", "practicing leadership games",
            "studying famous poets", "learning to recite plays", "practicing calligraphy with ink", "training in hunting etiquette", "learning to design patterns for fabrics",
            "practicing drawing animals", "studying ancient history", "learning to organize libraries", "practicing constructing miniature furniture", "training in ceremonial riding",
            "learning courtly speech", "practicing poetry composition", "studying moral tales", "learning to keep journals", "practicing sketching architecture",
            "training in proper bowing", "learning to handle ceremonial weapons", "practicing fencing footwork", "studying geography of the kingdom", "learning to maintain gardens",
            "practicing reciting epics", "training in horseback endurance", "learning to maintain small livestock", "practicing miniature boat construction", "studying civic laws",
            "learning heraldic symbols", "practicing theatrical gestures", "training in navigation with stars", "learning to lead small hunts", "practicing ceremonial dining",
            "studying classical rhetoric", "learning to conduct minor negotiations", "practicing drawing maps of estates", "training in ceremonial archery", "learning basic herbal knowledge",
            "practicing painting still life", "learning to read classical texts aloud", "training in miniature military drills", "practicing reciting speeches from memory", "learning to compose short musical pieces",
            "practicing riding in formations", "training in horsemanship games", "learning to organize events", "practicing sketching clothing designs", "studying moral philosophy tales",
            "learning ceremonial etiquette for guests", "practicing decorative carving", "training in falconry displays", "learning to write invitations", "practicing miniature landscape painting",
            "studying famous explorers’ routes", "learning to conduct small ceremonies", "practicing horse riding for pageantry", "training in etiquette for formal greetings", "learning to design small fountains",
            "practicing making ornamental objects", "training in ceremonial sword drills", "learning to arrange flowers", "practicing sketching animals", "studying laws of the kingdom",
            "learning heraldic drawing", "practicing miniature model building", "training in rowing techniques", "learning to compose simple plays", "practicing small-scale architecture drawings",
            "training in horseback competitions", "learning to maintain musical instruments", "practicing dance steps for balls", "studying famous generals", "learning to write speeches",
            "practicing ceremonial gestures", "training in archery competitions", "learning to organize small festivals", "practicing drawing family portraits", "studying foreign languages",
            "learning to maintain stables", "practicing miniature furniture design", "training in horseback drills for pageantry", "learning to write letters with flourish", "practicing composing poetry",
            "training in ceremonial hunting etiquette", "learning to maintain gardens and hedges", "practicing drawing botanical illustrations", "studying ancient myths", "learning ceremonial greetings",
            "practicing reciting classical poetry", "training in miniature military formations", "learning to construct small mechanical devices", "practicing sketching architectural details", "studying principles of geometry",
            "learning to lead peers in games", "practicing maintaining ceremonial equipment", "training in riding over obstacles", "learning to manage small events", "practicing decorating rooms for occasions",
            "studying courtly manners", "learning to prepare small feasts", "practicing miniature painting of landscapes", "training in horsemanship displays", "learning ceremonial bowing",
            "practicing minor public speaking", "training in managing small hunts", "learning to keep journals of travels", "practicing drawing maps of estates", "studying astronomy for navigation",
            "learning to compose music for family events", "practicing calligraphy in decorative style", "training in ceremonial archery", "learning etiquette for formal receptions", "practicing sketching animals for study",
            "studying history of famous battles", "learning to conduct musical recitals", "practicing miniature garden design", "training in ceremonial swordplay", "learning to write invitations and announcements"
        ] #230
        h_f_k_projects = [
            "practicing embroidery", "learning needlepoint", "designing clothing patterns", "practicing painting", "learning watercolor techniques",
            "practicing drawing", "learning calligraphy", "studying music theory", "learning to play instruments", "practicing piano",
            "learning to play the harp", "practicing singing", "studying dance", "learning ballet", "practicing social etiquette",
            "learning manners for court", "studying poetry", "practicing recitation", "learning foreign languages", "studying literature",
            "practicing composing letters", "learning household management", "training in gardening", "practicing floral arranging", "learning to curate small collections",
            "practicing storytelling", "learning theater performance", "practicing acting", "learning table etiquette", "practicing hosting guests",
            "studying history", "learning geography", "practicing painting miniatures", "learning to decorate rooms", "studying classical art",
            "practicing drawing landscapes", "learning to manage household finances", "practicing embroidery of household linens", "learning etiquette for visitors", "practicing creating decorative items",
            "training in horse riding", "practicing horsemanship", "learning fencing basics", "practicing walking gracefully", "studying astronomy",
            "learning navigation basics", "practicing designing gardens", "learning to care for pets", "practicing drawing animals", "studying moral philosophy",
            "learning to write poetry", "practicing reciting poems", "training in miniature sculpture", "practicing calligraphy for letters", "learning etiquette for balls",
            "practicing dance steps for social events", "learning to arrange social gatherings", "practicing playing small instruments", "learning to sing harmonies", "practicing acting in small plays",
            "studying classical myths", "learning to prepare tea ceremonies", "practicing making decorative crafts", "learning embroidery for clothing", "practicing knitting",
            "learning to manage personal belongings", "practicing decorating small rooms", "learning painting techniques for walls", "practicing floral designs for events", "learning etiquette for presentations",
            "practicing composing short musical pieces", "training in basic etiquette for social interactions", "learning to maintain small gardens", "practicing sketching furniture designs", "learning storytelling for guests",
            "practicing reciting historical tales", "learning to organize small events", "practicing miniature painting", "learning to prepare small gifts", "practicing decorative stitching",
            "learning to organize collections of objects", "practicing designing patterns for textiles", "training in horseback games", "practicing hosting small gatherings", "learning to manage servants",
            "practicing letter writing for introductions", "learning to compose invitations", "practicing miniature embroidery", "learning to conduct musical rehearsals", "practicing acting in family performances",
            "learning to organize study schedules", "practicing decorative arts", "learning to maintain flowers and plants", "practicing drawing architectural features", "learning to curate small libraries",
            "practicing painting small portraits", "learning to make decorative boxes", "practicing jewelry making", "learning to design ribbons", "practicing organizing costumes",
            "learning to design small furniture", "practicing miniature modeling", "learning etiquette for hosting events", "practicing dance for formal occasions", "learning to manage household inventories",
            "practicing preparing flowers for display", "learning to write invitations elegantly", "practicing sketching landscapes", "learning to design clothing accessories", "practicing playing harpsichord",
            "learning to maintain small pets", "practicing drawing portraits", "learning to supervise small household tasks", "practicing theatrical gestures", "learning to arrange furniture for salons",
            "practicing recitation of poetry for guests", "learning to curate family artifacts", "practicing creating decorative patterns", "learning to decorate music rooms", "practicing flower arrangements for events",
            "learning to design small outdoor spaces", "practicing acting for private performances", "learning to plan seasonal celebrations", "practicing music composition", "learning to write family histories",
            "practicing drawing maps of estates", "learning to conduct tea ceremonies", "practicing miniature painting of animals", "learning to prepare small feasts", "practicing decorative painting",
            "learning to organize tutors", "practicing social introductions", "learning to design small garden layouts", "practicing arranging small exhibitions", "learning to manage small estates",
            "practicing preparing gifts for visitors", "learning to organize children’s lessons", "practicing decorative embroidery for linens", "learning to supervise household staff", "practicing arranging musical recitals",
            "learning to arrange furniture for gatherings", "practicing making costumes for performances", "learning to design ceremonial attire", "practicing miniature architecture models", "learning to maintain gardens for flowers",
            "practicing arranging flowers for ceremonies", "learning to design ornamental patterns", "practicing painting murals", "learning to curate collections of curiosities", "practicing preparing invitations for social events",
            "learning to conduct music lessons", "practicing hosting small musical gatherings", "learning to design ribbons for clothing", "practicing decorative weaving", "learning to curate botanical specimens",
            "practicing maintaining pets", "learning to design personal journals", "practicing illustrating books", "learning to arrange furniture for guests", "practicing organizing costume wardrobes",
            "learning to design miniature gardens", "practicing decorating small rooms for social gatherings", "learning to prepare small gifts for friends", "practicing arranging flowers in vases", "learning to design patterns for embroidery",
            "practicing musical accompaniment", "learning to conduct small plays", "practicing designing jewelry pieces", "learning to maintain personal clothing", "practicing decorating small halls",
            "learning to arrange musical performances", "practicing organizing seasonal celebrations", "learning to design and maintain flowerbeds", "practicing acting for social gatherings", "learning to prepare small artistic crafts",
            "practicing composing poetry for events", "learning to supervise artistic projects", "practicing miniature painting for gifts", "learning to curate small exhibitions", "practicing decorative writing",
            "learning to arrange table settings", "practicing preparing musical programs", "learning to organize dances", "practicing floral arrangements for family events", "learning to design decorative objects",
            "practicing sketching interiors", "learning to organize artistic workshops", "practicing painting for social gatherings", "learning to manage small-scale artistic projects", "practicing arranging ceremonial events",
            "learning to design small sculptures", "practicing miniature musical composition", "learning to decorate clothing for occasions", "practicing hosting small salons", "learning to arrange ceremonial flowers",
            "practicing drawing decorative patterns", "learning to design personal ornaments", "practicing curating botanical illustrations", "learning to organize small social games", "practicing composing letters elegantly",
            "learning to maintain miniature gardens", "practicing arranging flowers for celebrations", "learning to design costumes for private plays", "practicing decorative needlework", "learning to prepare invitations for events",
            "practicing miniature painting of landscapes", "learning to arrange furniture for performances", "practicing curating personal collections", "learning to host small musical evenings", "practicing designing embroidery patterns",
            "learning to arrange decorations for festivals", "practicing decorative arts for gifts", "learning to design and maintain small libraries", "practicing composing small plays", "learning to supervise social gatherings",
            "practicing miniature sculpture creation", "learning to arrange musical lessons", "practicing decorating personal rooms", "learning to design floral arrangements for ceremonies", "practicing creating small artistic projects",
            "learning to maintain artistic tools", "practicing curating miniature collections", "learning to design ornamental layouts", "practicing arranging social events", "learning to organize theatrical performances"
        ] #225
        ideal_lives_m = [
            "owning a sprawling estate with gardens", "traveling through Europe extensively", "becoming a renowned scholar", "holding a high-ranking military position", "becoming a master craftsman",
            "owning a successful trading business", "becoming a famous musician", "hosting lavish parties for nobility", "writing a celebrated book", "being elected to political office",
            "owning a fleet of ships", "becoming a wealthy landowner", "being recognized for artistic talent", "founding a charitable institution", "becoming a respected judge",
            "managing multiple properties", "owning a vineyard producing fine wines", "being a famous poet", "becoming a respected physician", "traveling to distant colonies",
            "owning a grand library", "being a celebrated explorer", "being a patron of the arts", "becoming a renowned architect", "owning rare collections of art",
            "leading a regiment", "hosting cultural salons", "being a well-known philosopher", "owning multiple homes in the city and countryside", "becoming a master in dueling",
            "gaining fame for scientific discovery", "being a skilled diplomat", "owning a luxurious carriage", "establishing a family legacy", "being a renowned historian",
            "building a private chapel", "being a successful banker", "owning a famous inn or tavern", "being skilled in falconry", "writing plays performed in theaters",
            "owning a personal theater", "being recognized for architectural designs", "owning an orchard and producing rare fruits", "being a celebrated mathematician", "owning a private zoo",
            "becoming a master hunter", "hosting influential social gatherings", "being recognized as a master sailor", "owning a collection of rare books", "being famous for horsemanship",
            "being a noted cartographer", "owning a private observatory", "becoming a respected minister", "being a recognized artist", "owning a series of shops",
            "becoming a famous blacksmith", "being known for philanthropy", "owning a prominent tavern", "leading a local militia", "becoming a respected botanist",
            "being a wealthy merchant", "owning valuable land in multiple regions", "becoming a master navigator", "hosting famous duels", "being a renowned engineer",
            "owning a fine collection of musical instruments", "being a successful innkeeper", "becoming a respected astronomer", "owning a family manor", "being a famous playwright",
            "becoming an influential advisor", "owning a small fleet for trade", "being a skilled hunter and fisherman", "becoming a famous sculptor", "owning a vineyard in the countryside",
            "being a celebrated poet in society", "owning a collection of exotic animals", "becoming a master craftsman in metalwork", "hosting intellectual gatherings", "owning a library of manuscripts",
            "becoming a famous surgeon", "owning land near a river for trade", "being a renowned dancer", "owning a mansion in the city", "being famous for scientific observations",
            "owning a personal chapel or temple", "being a respected philosopher in salons", "owning property in multiple towns", "being a master carpenter", "owning a private garden with rare plants",
            "being a well-known mapmaker", "owning several farms", "being a skilled architect", "owning a small publishing house", "becoming a recognized historian",
            "owning a private art gallery", "being a noted musician or composer", "owning a distillery", "becoming a master of etiquette and social hosting", "owning a theater troupe",
            "being a famous duelist", "owning rare and valuable horses", "being a known philanthropist", "owning a series of workshops for artisans", "becoming a well-known storyteller",
            "owning a large estate with hunting grounds", "being a celebrated poet in foreign lands", "owning a vineyard producing rare wine", "being a skilled navigator of rivers", "owning a private study with rare books",
            "being recognized for literary achievements", "owning a manor with a private chapel", "being a famous teacher or mentor", "owning a fleet of trading vessels", "being a master painter",
            "owning a garden of exotic plants", "being a respected religious figure", "owning a famous collection of coins", "being a master brewer", "owning a countryside retreat",
            "being a renowned soldier", "owning a private chapel with valuable artifacts", "being a famous astronomer", "owning a prestigious inn", "being a master horse trainer",
            "owning a workshop for artisans", "being recognized for charitable contributions", "owning a grand library of rare works", "being a celebrated scientist", "owning a personal collection of maps",
            "being a well-known socialite", "owning land for farming and trade", "being recognized for architectural achievements", "owning a hunting lodge", "being famous for exploration",
            "owning property with natural resources", "being a skilled diplomat", "owning an estate with gardens and fountains", "being a famous sculptor", "owning a private music hall",
            "being recognized for invention", "owning rare manuscripts", "being a master painter of portraits", "owning multiple city homes", "being a renowned poet in multiple regions",
            "owning private boats for travel", "being famous for martial skills", "owning a personal observatory for astronomy", "being a respected scientist in society", "owning workshops for various trades",
            "being recognized for leadership in the military", "owning rare jewelry collections", "being a master of foreign languages", "owning private hunting grounds", "being famous for philosophical writings",
            "owning estates near rivers and ports", "being a respected tutor or scholar", "owning several farms producing luxury goods", "being a celebrated author", "owning a personal chapel and library",
            "being a master musician", "owning a distillery for fine spirits", "being known for collecting rare artifacts", "owning a vineyard and winery", "being a master architect of homes",
            "owning a fleet for commerce", "being recognized for political influence", "owning multiple workshops for artisans", "being famous for exploration of distant lands", "owning a large garden with fountains",
            "being a master in fencing and dueling", "owning a collection of rare musical instruments", "being famous for designing estates", "owning land with natural springs", "being recognized for literary contributions",
            "owning property in multiple regions", "being a master navigator of ships", "owning a small publishing press", "being famous for charitable work", "owning rare animals for study",
            "being a master painter of landscapes", "owning a private theater", "being recognized for philosophical debates", "owning a vineyard and fruit orchards", "being famous for social influence",
            "owning estates with forests for hunting", "being a master of martial arts and swordsmanship", "owning rare artworks", "being recognized as a patron of the arts", "owning a collection of scientific instruments",
            "being famous for historical research", "owning a private chapel with intricate designs", "being recognized for leadership in local politics", "owning private stables with prized horses", "being famous for composing music",
            "owning workshops for crafting luxury items", "being recognized for military strategy", "owning a grand estate in the city", "being famous for literary salons", "owning a private library of rare manuscripts",
            "being recognized for inventions", "owning private gardens with exotic plants", "being famous for philosophical treatises", "owning a fleet of ships for trade", "being a master in public speaking",
            "owning estates with multiple dwellings", "being recognized for scientific discoveries", "owning a vineyard producing exceptional wine", "being famous for organizing cultural events", "owning workshops producing art",
            "being a master in falconry", "owning a collection of rare coins and gems", "being recognized for architecture", "owning estates with decorative fountains", "being famous for painting portraits",
            "owning a personal observatory for celestial study", "being recognized for poetry", "owning a hunting lodge in the countryside", "being famous for organizing tournaments", "owning rare manuscripts of knowledge",
            "being recognized for charity work", "owning a private chapel with artwork", "being a master horse trainer", "owning several city properties", "being famous for music composition",
            "owning workshops for metalwork and crafts", "being recognized for exploration", "owning a grand library with rare books", "being famous for teaching and mentorship", "owning a collection of exotic plants",
            "being recognized for military service", "owning a fleet for private use", "being famous for hosting intellectual salons", "owning estates across regions", "being recognized for civic contributions",
            "owning a vineyard with rare grape varieties", "being famous for designing gardens", "owning personal boats for leisure", "being recognized for leadership in society", "owning rare and exotic animals",
            "being famous for philosophical writings", "owning estates with rivers and ponds", "being recognized for scholarly achievements", "owning a personal chapel and art collection", "being famous for music performance",
            "owning workshops producing fine goods", "being recognized for contributions to science", "owning rare maps of distant lands", "being famous for oratory", "owning estates with hunting grounds",
            "being recognized for poetry and literature", "owning a grand home with multiple wings", "being famous for hosting artistic gatherings", "owning a private garden with sculptures", "being recognized for charitable influence"
        ] #255
        ideal_lives_f = [
            "owning a grand estate with gardens", "traveling through Europe extensively", "being a renowned patron of the arts", "hosting celebrated salons", "becoming a respected writer",
            "owning multiple homes", "being famous for musical talent", "owning a personal art collection", "being recognized for embroidery or textile arts", "overseeing large estates successfully",
            "being a social influencer among nobility", "having a well-known library of rare books", "being celebrated for poetry", "owning a private theater", "being a skilled painter",
            "hosting intellectual gatherings", "being recognized for philanthropy", "owning vineyards or gardens", "being famous for fashion design", "being a respected teacher of arts and etiquette",
            "owning a personal chapel", "being influential in political circles", "hosting grand balls and feasts", "being a master of languages", "owning exotic animals",
            "being famous for music composition", "owning a series of workshops for artisans", "being a recognized philosopher", "owning a collection of jewelry", "being a skilled equestrian",
            "hosting cultural and literary events", "being celebrated for dance", "owning a private chapel with artwork", "being known for charitable works", "owning a grand garden with fountains",
            "being famous for literary salons", "owning rare manuscripts", "being recognized for organizational skills in society", "owning workshops producing fine crafts", "being a skilled harpist",
            "hosting music recitals", "being famous for orchestration", "owning multiple city properties", "being recognized for teaching younger generations", "owning decorative estates",
            "being celebrated for hosting fashion displays", "owning rare porcelain collections", "being famous for curating botanical gardens", "owning a personal observatory", "being a patron of science",
            "hosting poetry readings", "being recognized for literary critique", "owning a collection of rare textiles", "being celebrated for theatrical productions", "owning multiple estates",
            "being famous for charitable events", "owning a private music hall", "being recognized for education of daughters", "owning a vineyard with rare wines", "being a master of household management",
            "hosting masquerade balls", "being famous for composing songs", "owning exotic plants", "being recognized for mentorship of young women", "owning a collection of fine art",
            "being celebrated for embroidery work", "owning workshops for fine sewing", "being a skilled singer", "owning estates in different regions", "being a patron of painters",
            "hosting literary competitions", "being recognized for social strategy", "owning a collection of sculptures", "being famous for painting miniatures", "owning a personal chapel library",
            "being a master of etiquette", "hosting diplomatic gatherings", "being recognized for music teaching", "owning gardens with rare flowers", "being famous for arranging cultural events",
            "owning workshops for instrument making", "being celebrated for hosting dinner parties", "owning a collection of clocks", "being recognized for language skills", "owning a private gallery",
            "being famous for charitable patronage", "owning estates with private chapels", "being recognized for curating art", "owning a collection of manuscripts", "being a skilled dancer",
            "hosting musical competitions", "being famous for hosting salons of poets", "owning estates near rivers for leisure", "being recognized for philosophical knowledge", "owning a private zoo",
            "being celebrated for arranging social festivals", "owning workshops for painting and crafts", "being famous for composing poetry", "owning multiple libraries", "being recognized for philanthropy in education",
            "owning estates with fountains and gardens", "being a patron of composers", "hosting theatrical performances", "being famous for collecting rare books", "owning personal theaters",
            "being recognized for training musicians", "owning gardens with mazes", "being celebrated for social etiquette mastery", "owning decorative fountains", "being famous for supporting explorers",
            "owning a vineyard producing fine wine", "being recognized for textile arts", "owning workshops for jewelry making", "being celebrated for hosting balls", "owning estates with hunting grounds",
            "being a recognized social strategist", "owning rare musical instruments", "being famous for curating botanical specimens", "owning workshops for sculpture", "being recognized for hosting salons of philosophers",
            "owning personal carriage collections", "being celebrated for educational mentoring", "owning estates with guest houses", "being famous for hosting fashion salons", "owning a collection of fine fabrics",
            "being recognized for composing songs", "owning gardens with ornamental statues", "being celebrated for hosting charitable events", "owning a library of poetry", "being famous for personal music recitals",
            "owning estates with ballrooms", "being recognized for art criticism", "owning a private chapel with musical instruments", "being celebrated for arranging social games", "owning a personal gallery of paintings",
            "being famous for mentoring young artists", "owning workshops for textile production", "being recognized for managing family estates", "owning a collection of rare coins", "being celebrated for hosting operas",
            "owning estates with libraries", "being famous for patronage of literature", "owning a collection of exotic birds", "being recognized for musical composition", "owning gardens for outdoor performances",
            "being celebrated for curating personal art collections", "owning estates with guest lodges", "being famous for managing social events", "owning a private gallery of sculptures", "being recognized for organizing cultural visits",
            "owning workshops for art apprentices", "being celebrated for hosting tea ceremonies", "owning estates with private chapels", "being famous for supporting young writers", "owning collections of rare manuscripts",
            "being recognized for philanthropic contributions", "owning a personal theater troupe", "being celebrated for hosting educational salons", "owning gardens with rare flowers", "being famous for orchestrating music performances",
            "owning estates with fountains and statues", "being recognized for managing artistic workshops", "owning collections of rare jewelry", "being celebrated for hosting literary evenings", "owning multiple estates across regions",
            "being famous for cultural influence", "owning a personal observatory for astronomy", "being recognized for patronage of sciences", "owning gardens with elaborate mazes", "being celebrated for orchestration of social events",
            "owning estates with miniature landscapes", "being famous for personal compositions", "owning a collection of decorative arts", "being recognized for hosting intellectual discussions", "owning personal lodges for leisure",
            "being celebrated for educational mentorship", "owning workshops producing luxury items", "being famous for hosting music evenings", "owning estates with ornamental ponds", "being recognized for social philanthropy",
            "owning collections of rare plants", "being celebrated for hosting artistic exhibitions", "owning a library of scientific texts", "being famous for musical instruction", "owning gardens for private leisure",
            "being recognized for cultural gatherings", "owning estates with guest accommodations", "being celebrated for arranging literary circles", "owning a collection of fine paintings", "being famous for orchestration of events",
            "owning a private chapel with art", "being recognized for music performances", "owning estates with orchards", "being celebrated for hosting social festivals", "owning workshops for craft education",
            "being famous for mentoring young musicians", "owning gardens for public display", "being recognized for literary achievements", "owning estates with fountains and decorative statues", "being celebrated for hosting cultural salons",
            "owning collections of musical manuscripts", "being famous for supporting artistic talent", "owning private galleries of art", "being recognized for educational patronage", "owning estates with private theaters",
            "being celebrated for orchestration of balls", "owning workshops for sculpture and painting", "being famous for cultivating social influence", "owning estates with elaborate gardens", "being recognized for literary mentorship",
            "owning collections of rare musical instruments", "being celebrated for hosting salons of musicians", "owning personal gardens with sculptures", "being famous for philanthropic works", "owning estates with ballrooms and libraries",
            "being recognized for organizing musical recitals", "owning workshops producing artistic crafts", "being celebrated for hosting operatic events", "owning gardens with exotic plants", "being famous for literary salons",
            "owning private music halls", "being recognized for educational guidance of young women", "owning collections of rare fabrics", "being celebrated for hosting intellectual gatherings", "owning estates across regions with decorative gardens",
            "being famous for patronage of composers", "owning personal observatories for study", "being recognized for art curation", "owning workshops for instrument crafting", "being celebrated for hosting poetry readings"
        ] #230
        num=randint(0,100)
        if num<50:
            if age<16:
                if status=="extreme poverty" or status=="poverty" or status=="unreliable comfort":
                    if gender==m:
                        long_term_project=l_m_k_projects[randint(0,174)]
                    else:
                        long_term_project=l_f_k_projects[randint(0,189)]
                else:
                    if gender==m:
                        long_term_project=h_m_k_projects[randint(0,229)]
                    else:
                        long_term_project=h_f_k_projects[randint(0,224)]
            else:
                if status=="extreme poverty" or status=="poverty" or status=="unreliable comfort":
                    if gender==m:
                        long_term_project=l_m_projects[randint(0,249)]
                    else:
                        long_term_project=l_f_projects[randint(0,249)]
                else:
                    if gender==m:
                        long_term_project=h_m_projects[randint(0,209)]
                    else:
                        long_term_project=h_f_projects[randint(0,224)]
        else:
            long_term_project= "none"

        process_project=[]
        lf_pp = [

# BASIC SURVIVAL SKILLS (1–80)

"How to secure food daily",
"How to identify edible plants",
"How to avoid spoiled food",
"How to stretch meals with water or bread",
"How to bargain for cheaper goods",
"How to hide small savings safely",
"How to recognize unsafe water",
"How to fetch water efficiently",
"How to carry heavy loads safely",
"How to avoid injury during labor",
"How to clean wounds",
"How to stop bleeding with cloth",
"How to recognize infection signs",
"How to rest without losing wages",
"How to wake early consistently",
"How to survive cold nights",
"How to survive heat in crowded rooms",
"How to find informal work daily",
"How to read employer mood",
"How to avoid being dismissed early",
"How to endure long work hours",
"How to protect belongings in public",
"How to avoid theft in crowds",
"How to recognize dangerous areas",
"How to walk safely at night",
"How to avoid harassment",
"How to negotiate wages",
"How to ask for extra pay politely",
"How to accept rejection without escalation",
"How to manage hunger during work",
"How to ration food over days",
"How to reuse clothing",
"How to repair torn fabric",
"How to make simple shoes last longer",
"How to keep hair practical for work",
"How to maintain basic hygiene without facilities",
"How to wash clothes without soap",
"How to dry clothes quickly",
"How to avoid illness spread",
"How to care for sick family members",
"How to recognize fever",
"How to care for burns",
"How to manage exhaustion",
"How to recover after injury",
"How to sleep in crowded spaces",
"How to secure sleeping area",
"How to protect children during work",
"How to carry infants safely",
"How to share food fairly",
"How to store leftovers safely",
"How to avoid spoiled milk or meat",
"How to identify cheap nutritious foods",
"How to cook simple porridge",
"How to boil water safely",
"How to make fire without tools",
"How to gather firewood legally",
"How to avoid fines or punishment",
"How to recognize authority risk",
"How to comply with rules quickly",
"How to avoid escalating conflicts",
"How to keep calm under pressure",
"How to manage stress silently",
"How to endure pain without stopping work",
"How to recognize safe strangers",
"How to build informal alliances",
"How to ask for help discreetly",
"How to repay small debts",
"How to avoid falling into debt traps",
"How to track small earnings",
"How to hide money securely",
"How to avoid losing coins",
"How to prioritize spending",
"How to decide between food and tools",
"How to plan tomorrow’s survival",
"How to prepare for sudden unemployment",

# DOMESTIC & HOUSEHOLD SKILLS (81–160)

"How to clean floors efficiently",
"How to scrub stains from wood",
"How to wash dishes without breaking them",
"How to polish metal tools",
"How to fold linens properly",
"How to iron clothes with basic heat",
"How to sew simple stitches",
"How to repair seams",
"How to replace buttons",
"How to mend tears invisibly",
"How to patch worn fabric",
"How to spin thread manually",
"How to weave simple cloth",
"How to wash clothing in rivers",
"How to remove stains without soap",
"How to carry water indoors safely",
"How to cook basic stews",
"How to prepare bread dough",
"How to bake in shared ovens",
"How to manage kitchen fire safely",
"How to chop vegetables quickly",
"How to peel food efficiently",
"How to preserve food short-term",
"How to store grains safely",
"How to protect food from rats",
"How to clean cooking pots",
"How to maintain household order",
"How to organize small living space",
"How to reuse containers",
"How to repair broken tools",
"How to clean windows simply",
"How to sweep effectively",
"How to remove ash and soot",
"How to handle laundry loads",
"How to carry baskets efficiently",
"How to clean shared spaces quickly",
"How to prepare baths without plumbing",
"How to assist childbirth (basic knowledge)",
"How to care for newborns",
"How to swaddle infants",
"How to soothe crying children",
"How to maintain hygiene for children",
"How to feed children cheaply",
"How to teach children basic behavior",
"How to keep children safe in streets",
"How to clean animal areas",
"How to feed domestic animals",
"How to handle eggs safely",
"How to store dairy products",
"How to prepare simple preserves",
"How to reuse scraps creatively",
"How to stretch cleaning supplies",
"How to maintain work tools",
"How to sharpen small blades",
"How to organize shared work tasks",
"How to follow employer instructions precisely",
"How to anticipate household needs",
"How to avoid mistakes in service",
"How to manage multiple tasks at once",
"How to work quickly under pressure",
"How to clean efficiently before inspection",
"How to prepare rooms for guests",
"How to handle sudden demands",

# TEXTILE / CRAFT / WORK SKILLS (161–240)

"How to sew clothing professionally",
"How to embroider basic patterns",
"How to make lace trim",
"How to weave baskets",
"How to spin wool",
"How to dye fabric with plants",
"How to cut fabric economically",
"How to pattern simple garments",
"How to repair uniforms",
"How to tailor basic dresses",
"How to make aprons",
"How to mend shoes",
"How to work in candle making",
"How to dip candles properly",
"How to make soap",
"How to roll thread spools",
"How to use simple looms",
"How to sort textiles by quality",
"How to fold finished garments",
"How to pack goods for sale",
"How to price handmade items",
"How to sell goods in markets",
"How to attract customers politely",
"How to manage small trade stall",
"How to count earnings accurately",
"How to handle coins and change",
"How to avoid fraud in trade",
"How to recognize valuable cloth",
"How to reuse fabric scraps",
"How to repair torn lace",
"How to copy clothing designs",
"How to follow fashion trends",
"How to produce items quickly",
"How to maintain production rhythm",
"How to work under supervision",
"How to meet deadlines",
"How to maintain quality standards",
"How to handle customer complaints",
"How to negotiate craft prices",
"How to deliver goods safely",
"How to transport fragile items",
"How to work in groups efficiently",
"How to assist master artisans",
"How to learn guild rules informally",
"How to observe skilled workers",
"How to imitate techniques",
"How to correct mistakes quickly",
"How to maintain steady handwork",
"How to increase production speed",
"How to avoid wasting materials",
"How to prepare work materials daily",
"How to clean workshop space",
"How to store tools safely",
"How to organize sewing kits",
"How to repair tools",
"How to maintain consistency in craft",

# SOCIAL SURVIVAL SKILLS (241–320)

"How to read social hierarchies",
"How to behave around employers",
"How to avoid offending authority",
"How to speak politely",
"How to stay unnoticed when needed",
"How to observe without drawing attention",
"How to interpret tone of voice",
"How to recognize anger early",
"How to de-escalate conflict",
"How to avoid gossip traps",
"How to spread information safely",
"How to protect reputation",
"How to build small alliances",
"How to maintain friendships strategically",
"How to avoid betrayal",
"How to choose trustworthy people",
"How to recognize manipulation",
"How to respond to insults calmly",
"How to avoid public humiliation",
"How to act in crowded spaces",
"How to behave in markets",
"How to interact with strangers safely",
"How to ask for favors politely",
"How to refuse requests safely",
"How to manage fear in public",
"How to act under surveillance",
"How to respect social customs",
"How to adapt behavior by context",
"How to recognize dangerous individuals",
"How to maintain dignity in poverty",
"How to survive shame situations",
"How to hide emotions effectively",
"How to observe court/elite behavior",
"How to imitate polite manners",
"How to avoid scandal",
"How to manage relationships with men safely",
"How to avoid exploitation",
"How to set personal boundaries",
"How to recognize unsafe offers",
"How to exit situations safely",
"How to navigate festivals and crowds",
"How to participate in community life",
"How to maintain quiet reputation",
"How to avoid legal trouble",
"How to understand basic rules of law",
"How to respond to officials",
"How to survive interrogation calmly",
"How to avoid being blamed",
"How to defend oneself verbally",
"How to remain invisible socially when needed",
"How to maintain modest presentation",
"How to observe fashion without copying too much",
"How to fit in different social spaces",
"How to manage embarrassment",
"How to recover from mistakes socially",
"How to maintain resilience after rejection",

# FAMILY / CHILDCARE / RELATIONSHIP SKILLS (321–380)

"How to care for infants safely",
"How to breastfeed effectively if applicable",
"How to prepare baby food",
"How to recognize child illness",
"How to soothe crying children",
"How to teach basic behavior",
"How to prevent childhood accidents",
"How to carry children safely during labor",
"How to manage multiple children",
"How to discipline gently",
"How to protect children in crowded streets",
"How to keep children clean",
"How to make clothing for children",
"How to manage household conflicts",
"How to support aging relatives",
"How to care for sick family members",
"How to distribute food fairly at home",
"How to manage household duties collectively",
"How to communicate needs within family",
"How to resolve family disputes",
"How to maintain household stability",
"How to protect family income",
"How to contribute to household survival",
"How to coordinate chores",
"How to support siblings emotionally",
"How to share responsibilities fairly",
"How to negotiate with family authority",
"How to maintain respect within family",
"How to manage grief in household",
"How to cope with loss",
"How to maintain hope during hardship",
"How to support pregnant relatives",
"How to assist childbirth informally",
"How to handle household emergencies",
"How to prepare for disasters",
"How to maintain unity under stress",
"How to balance work and family",
"How to manage emotional exhaustion",
"How to preserve family reputation",
"How to protect vulnerable members",

# PERSONAL DEVELOPMENT / INTELLECTUAL / PRACTICAL LEARNING (381–440)

"How to read basic letters or symbols",
"How to count money accurately",
"How to understand simple arithmetic",
"How to estimate costs",
"How to track small income",
"How to plan daily spending",
"How to understand contracts informally",
"How to learn by observation",
"How to imitate skilled workers",
"How to memorize instructions",
"How to improve memory",
"How to learn new tasks quickly",
"How to adapt to different employers",
"How to recognize useful knowledge",
"How to self-teach skills",
"How to stay disciplined daily",
"How to improve efficiency",
"How to reduce wasted effort",
"How to build endurance",
"How to manage fatigue",
"How to plan ahead short-term",
"How to anticipate problems",
"How to develop patience",
"How to control emotional reactions",
"How to remain focused during repetition",
"How to learn from mistakes",
"How to reflect on daily actions",
"How to develop practical intelligence",
"How to observe social patterns",
"How to recognize opportunity",
"How to improve communication subtly",
"How to maintain consistency in habits",
"How to improve speed of work",
"How to maintain quality under pressure",
"How to learn from elders",
"How to pass knowledge informally",
"How to adapt skills to different jobs",
"How to diversify income sources",
"How to prepare for uncertain future",
"How to think in survival terms",
"How to remain mentally resilient",

# LONG-TERM STRATEGIC / LIFE SKILLS (441–500)

"How to escape poverty traps",
"How to avoid long-term debt cycles",
"How to plan seasonal work migration",
"How to build long-term support networks",
"How to secure safer employment over time",
"How to transition between types of labor",
"How to improve social position gradually",
"How to protect oneself from exploitation long-term",
"How to identify better employers",
"How to learn transferable skills",
"How to accumulate small savings over years",
"How to invest time in useful skills",
"How to prioritize long-term survival",
"How to choose safer living arrangements",
"How to avoid dangerous households",
"How to recognize abusive patterns early",
"How to build independence gradually",
"How to reduce dependence on single employer",
"How to diversify work opportunities",
"How to maintain health over decades",
"How to prevent chronic injury",
"How to develop resilience to hardship",
"How to improve literacy over time",
"How to expand social awareness",
"How to observe economic patterns",
"How to understand class structure",
"How to recognize political changes",
"How to adapt to shifting markets",
"How to plan for family stability",
"How to secure children’s survival better",
"How to break cycles of exploitation",
"How to learn from other women’s experiences",
"How to build informal education networks",
"How to pass skills to younger siblings",
"How to create safer routines",
"How to maintain dignity long-term",
"How to avoid systemic risks",
"How to navigate institutions cautiously",
"How to prepare for emergencies",
"How to maintain adaptability",
"How to survive unpredictable economies",
"How to sustain hope through hardship",
"How to continuously improve practical competence",
"How to maintain lifelong learning mindset",
"How to survive and persist across changing conditions"
]
        lm_pp = [

# BASIC SURVIVAL SKILLS (1–80)

"How to secure daily food",
"How to identify cheap filling foods",
"How to stretch meals with bread or water",
"How to avoid spoiled food",
"How to recognize unsafe water",
"How to fetch water efficiently",
"How to carry heavy loads safely",
"How to prevent back injury during labor",
"How to endure long work hours",
"How to wake early consistently",
"How to survive cold weather",
"How to survive heat exposure",
"How to find daily labor opportunities",
"How to read hiring locations",
"How to approach employers for work",
"How to accept rejection without conflict",
"How to negotiate basic wages",
"How to protect earnings from theft",
"How to hide small savings",
"How to avoid dangerous neighborhoods",
"How to walk safely at night",
"How to recognize authority risk",
"How to comply with orders quickly",
"How to avoid punishment",
"How to reduce physical strain",
"How to rest efficiently during breaks",
"How to manage hunger at work",
"How to ration food",
"How to reuse clothing",
"How to repair torn garments",
"How to maintain shoes or bindings",
"How to wrap feet if shoeless",
"How to prevent blisters",
"How to clean minor wounds",
"How to stop bleeding with cloth",
"How to recognize infection",
"How to care for fever",
"How to recover from exhaustion",
"How to sleep in crowded spaces",
"How to secure sleeping area",
"How to protect belongings in public",
"How to avoid pickpockets",
"How to identify trustworthy strangers",
"How to avoid scams",
"How to manage debt carefully",
"How to track small earnings",
"How to prioritize spending",
"How to choose between food and tools",
"How to make fire without tools",
"How to gather firewood safely",
"How to carry tools efficiently",
"How to prepare for sudden unemployment",
"How to adapt to seasonal work",
"How to recognize bad employers",
"How to avoid exploitation",
"How to stay calm under pressure",
"How to endure physical pain",
"How to survive long travel on foot",
"How to navigate rural roads",
"How to move through cities safely",
"How to avoid arrest",
"How to follow rules correctly",
"How to minimize mistakes at work",
"How to stay unnoticed when needed",
"How to observe others for cues",
"How to learn tasks quickly",
"How to follow instructions precisely",
"How to manage fatigue",
"How to recover energy quickly",
"How to maintain motivation under hardship",
"How to survive illness without help",
"How to recognize danger early",
"How to respond to emergencies",
"How to secure shelter",

# WORK / LABOR SKILLS (81–160)

"How to dig soil efficiently",
"How to carry bricks",
"How to load and unload cargo",
"How to break stone in quarry work",
"How to mix mortar",
"How to build scaffolding",
"How to repair roads",
"How to transport goods by cart",
"How to handle horses or mules",
"How to clean stables",
"How to shovel grain",
"How to stack materials safely",
"How to lift heavy objects properly",
"How to maintain physical endurance",
"How to work in construction crews",
"How to assist carpenters",
"How to cut wood",
"How to split logs",
"How to operate simple tools",
"How to maintain tools",
"How to sharpen blades",
"How to repair equipment",
"How to assist blacksmith work",
"How to carry coal or ore",
"How to work in mines",
"How to ventilate tunnels",
"How to avoid mine hazards",
"How to clean workshops",
"How to assist artisans",
"How to measure materials roughly",
"How to sort goods",
"How to pack shipments",
"How to deliver messages",
"How to run errands",
"How to assist merchants",
"How to sell goods informally",
"How to call out goods in markets",
"How to attract customers",
"How to handle coins",
"How to give correct change",
"How to avoid fraud in trade",
"How to carry passengers’ luggage",
"How to assist in inns",
"How to clean rooms",
"How to serve food",
"How to wash dishes",
"How to clean streets",
"How to remove waste",
"How to assist dock work",
"How to load ships",
"How to tie cargo",
"How to work as porter",
"How to assist military logistics",
"How to maintain camp supplies",
"How to cook basic meals",
"How to bake bread",
"How to assist butchers",
"How to prepare raw food",
"How to clean fish or meat",
"How to work in bakeries",
"How to maintain ovens",
"How to carry firewood",
"How to assist printing presses",
"How to set type",
"How to fold printed sheets",
"How to distribute pamphlets",
"How to assist warehouses",
"How to count stock",
"How to assist farmers",
"How to harvest crops",
"How to weed fields",
"How to carry baskets",
"How to feed animals",
"How to maintain repetitive labor pace",
"How to follow foreman commands",

# TRADE / APPRENTICESHIP SKILLS (161–240)

"How to join apprenticeship",
"How to obey master tradesman",
"How to observe skilled work",
"How to copy techniques",
"How to repeat drills",
"How to clean workshop daily",
"How to maintain discipline",
"How to learn guild rules",
"How to carry materials for master",
"How to prepare tools",
"How to organize workspace",
"How to follow production sequences",
"How to measure accurately",
"How to cut materials precisely",
"How to handle trade secrecy",
"How to maintain punctuality",
"How to assist senior workers",
"How to complete repetitive tasks",
"How to improve speed",
"How to reduce waste",
"How to recognize quality materials",
"How to sort defects",
"How to repair goods",
"How to polish finished items",
"How to pack products",
"How to deliver goods",
"How to interact with customers",
"How to take instructions from clients",
"How to calculate basic pricing",
"How to manage small accounts",
"How to handle trade disputes",
"How to learn market demand",
"How to adjust output to demand",
"How to assist inventory management",
"How to store goods safely",
"How to protect goods from damage",
"How to load wagons for trade",
"How to maintain trade tools",
"How to sharpen knives or tools",
"How to repair workshop equipment",
"How to assist metalworking",
"How to assist woodworking",
"How to assist textile production",
"How to weave or spin",
"How to dye materials",
"How to sew simple items",
"How to make ropes",
"How to assist candle making",
"How to assist soap making",
"How to follow production rhythm",
"How to meet deadlines",
"How to maintain output quality",
"How to adapt to different masters",
"How to prepare for journeyman stage",
"How to work under supervision",
"How to pass apprenticeship exams",
"How to learn export production",
"How to assist shipping goods",
"How to prepare trade documentation",

# SOCIAL SURVIVAL SKILLS (241–320)

"How to read social rank",
"How to behave around elites",
"How to avoid insulting authority",
"How to speak politely",
"How to stay unnoticed when needed",
"How to act confident in public",
"How to recognize dangerous people",
"How to avoid fights",
"How to de-escalate conflict",
"How to navigate crowded streets",
"How to avoid arrest",
"How to interpret orders correctly",
"How to avoid punishment",
"How to negotiate respectfully",
"How to ask for favors",
"How to refuse requests safely",
"How to build useful alliances",
"How to maintain friendships",
"How to avoid betrayal",
"How to detect manipulation",
"How to manage reputation",
"How to avoid gossip traps",
"How to control emotional reactions",
"How to survive humiliation",
"How to respond to insults calmly",
"How to maintain dignity",
"How to act in markets",
"How to interact with strangers",
"How to protect personal boundaries",
"How to avoid exploitation",
"How to behave in taverns",
"How to avoid gambling traps",
"How to navigate festivals",
"How to maintain neutrality in disputes",
"How to read body language",
"How to interpret tone",
"How to identify threats early",
"How to avoid scandal",
"How to manage romantic risks",
"How to avoid legal trouble",
"How to respond to officials",
"How to survive interrogation",
"How to avoid blame",
"How to defend oneself verbally",
"How to stay calm under pressure",
"How to maintain secrecy when needed",
"How to observe without being seen",
"How to imitate better manners",
"How to blend into groups",
"How to adapt behavior by situation",
"How to manage embarrassment",
"How to recover from mistakes",
"How to maintain resilience",
"How to survive social pressure",

# MILITARY / PHYSICAL SKILLS (321–380)

"How to march in formation",
"How to handle basic weapons",
"How to maintain rifle or musket",
"How to load firearms safely",
"How to aim and fire",
"How to clean weapons",
"How to follow drill commands",
"How to build camp shelters",
"How to dig trenches",
"How to carry supplies in military settings",
"How to endure forced marches",
"How to maintain physical conditioning",
"How to climb obstacles",
"How to defend oneself physically",
"How to fight with fists",
"How to wrestle",
"How to maintain endurance under stress",
"How to follow officer commands",
"How to guard posts",
"How to stand sentry",
"How to handle horses in army",
"How to maintain saddles",
"How to ride under pressure",
"How to navigate terrain",
"How to survive battlefield conditions",
"How to treat minor injuries",
"How to carry wounded",
"How to avoid panic",
"How to stay disciplined",
"How to follow chain of command",
"How to manage fear",
"How to observe enemy movement",
"How to maintain readiness",
"How to assist logistics",
"How to transport ammunition",
"How to follow military etiquette",
"How to survive barracks life",
"How to respond to emergencies",
"How to endure harsh discipline",
"How to avoid punishment in army",

# PERSONAL DEVELOPMENT / LIFE SKILLS (381–440)

"How to read basic text",
"How to count money accurately",
"How to estimate costs",
"How to understand contracts informally",
"How to track income",
"How to plan spending",
"How to save small amounts",
"How to avoid unnecessary expenses",
"How to learn by observation",
"How to improve memory",
"How to learn skills quickly",
"How to adapt to new jobs",
"How to self-teach trades",
"How to improve efficiency",
"How to build endurance",
"How to manage fatigue",
"How to stay disciplined",
"How to set daily goals",
"How to evaluate opportunities",
"How to avoid bad decisions",
"How to recognize useful knowledge",
"How to develop practical intelligence",
"How to learn from mistakes",
"How to adjust behavior strategically",
"How to stay consistent in habits",
"How to improve communication",
"How to read people better",
"How to manage stress",
"How to control impulses",
"How to avoid distraction",
"How to maintain focus",
"How to learn multiple trades",
"How to diversify income sources",
"How to plan short-term survival",
"How to anticipate problems",
"How to recognize opportunity",
"How to build work reputation",
"How to develop reliability",
"How to become indispensable at work",
"How to manage time efficiently",
"How to improve productivity",
"How to survive uncertainty",

# LONG-TERM STRATEGY / LIFE PATH SKILLS (441–500)

"How to escape poverty cycles",
"How to avoid chronic debt",
"How to move between employers safely",
"How to improve job status gradually",
"How to secure better wages over time",
"How to learn transferable skills",
"How to reduce dependence on single employer",
"How to find safer work environments",
"How to recognize exploitation early",
"How to build long-term alliances",
"How to save small amounts consistently",
"How to invest time in skill growth",
"How to transition from labor to skilled trade",
"How to expand social network carefully",
"How to protect long-term health",
"How to avoid permanent injury",
"How to maintain physical durability",
"How to read economic conditions",
"How to adapt to market changes",
"How to plan seasonal migration",
"How to support future family stability",
"How to protect future children",
"How to break intergenerational poverty",
"How to learn from experienced workers",
"How to create safer routines",
"How to avoid systemic traps",
"How to navigate institutions",
"How to prepare for emergencies",
"How to maintain adaptability",
"How to survive long-term instability",
"How to improve literacy over time",
"How to gain independence gradually",
"How to sustain resilience over life",
"How to continuously improve skills",
"How to build personal autonomy",
"How to survive and progress across changing conditions"
]
        hf_pp = [

# CORE EDUCATION & BASIC CULTURE (1–80)

"How to read fluently in French",
"How to read classical literature",
"How to read poetry with correct cadence",
"How to memorize passages of poetry",
"How to write elegant letters",
"How to maintain proper handwriting",
"How to use formal epistolary style",
"How to recognize classical references",
"How to understand mythology allusions",
"How to study moral philosophy texts",
"How to summarize readings politely",
"How to read religious scripture daily",
"How to interpret sermons",
"How to understand court news",
"How to follow political discourse safely",
"How to read gazettes critically",
"How to maintain reading discipline",
"How to study basic Latin phrases",
"How to learn Italian conversational phrases",
"How to learn German phrases for travel",
"How to understand basic arithmetic for accounts",
"How to count household expenses",
"How to calculate dowry values",
"How to track personal allowance",
"How to maintain ledger notes",
"How to understand inheritance basics",
"How to read legal documents superficially",
"How to understand etiquette manuals",
"How to memorize noble genealogies",
"How to recognize heraldic symbols",
"How to understand rank systems",
"How to interpret court protocol",
"How to follow salon intellectual debates",
"How to distinguish philosophical schools",
"How to summarize conversations discreetly",
"How to practice daily journaling",
"How to reflect in writing",
"How to maintain private diary safely",
"How to compose devotional reflections",
"How to write thank-you notes properly",
"How to write invitations formally",
"How to write apology letters gracefully",
"How to respond to correspondence promptly",
"How to keep correspondence organized",
"How to archive letters",
"How to seal letters with wax",
"How to manage visiting card etiquette",
"How to maintain address lists",
"How to memorize social obligations",
"How to plan correspondence schedules",
"How to maintain discretion in writing",
"How to avoid controversial phrasing",
"How to structure persuasive letters",
"How to adapt tone to recipient",
"How to understand literary symbolism",
"How to read theater scripts",
"How to interpret opera librettos",
"How to understand classical art themes",
"How to analyze portrait symbolism",
"How to study architecture aesthetics",
"How to recognize artistic styles",
"How to observe fashion plates critically",
"How to maintain intellectual curiosity",
"How to self-educate through books",
"How to learn from salon discussions",
"How to ask informed questions politely",
"How to listen attentively in salons",
"How to avoid appearing ignorant publicly",

# PERSONAL APPEARANCE & BEAUTY (81–160)

"How to maintain complexion care routines",
"How to apply powdered cosmetics subtly",
"How to select appropriate perfumes",
"How to maintain fragrance discipline",
"How to style hair in elaborate fashion",
"How to manage wigs or hairpieces",
"How to secure elaborate hairstyles",
"How to maintain curls overnight",
"How to adjust hair ornaments",
"How to select jewelry for occasions",
"How to match jewels with dress",
"How to clean jewelry safely",
"How to store jewelry securely",
"How to maintain gloves properly",
"How to select fabrics for gowns",
"How to coordinate color palettes",
"How to follow court fashion trends",
"How to adapt fashion modestly",
"How to avoid over-dressing",
"How to maintain elegant posture",
"How to walk gracefully in heels",
"How to curtsy correctly",
"How to sit with dignity",
"How to manage corset comfort",
"How to maintain refined gestures",
"How to use hand fan elegantly",
"How to control facial expressions",
"How to maintain calm appearance",
"How to smile appropriately in society",
"How to avoid showing embarrassment",
"How to maintain pale complexion standards",
"How to protect skin from sun",
"How to manage seasonal wardrobe",
"How to maintain embroidery on clothing",
"How to repair minor dress damage",
"How to select bonnet or headwear",
"How to arrange ribbons and lace",
"How to maintain wardrobe inventory",
"How to rotate gowns properly",
"How to prepare outfits for court",
"How to dress for mourning etiquette",
"How to dress for festivals",
"How to dress for informal salons",
"How to prepare travel wardrobe",
"How to maintain modest elegance",
"How to balance luxury and restraint",
"How to avoid fashion mistakes",
"How to manage dress trains",
"How to select appropriate footwear",
"How to maintain shoe cleanliness",
"How to adjust clothing fit",
"How to maintain corset discipline",
"How to appear composed under scrutiny",
"How to maintain dignity in public",
"How to ensure visual harmony of outfit",
"How to present oneself at court entrance",
"How to maintain composure during compliments",
"How to recover from wardrobe mishaps",
"How to manage perfume intensity",
"How to maintain elegance in motion",
"How to refine personal style gradually",

# SOCIAL LIFE & COURT ETIQUETTE (161–240)

"How to enter a salon correctly",
"How to greet nobility properly",
"How to manage introductions",
"How to exchange visiting cards",
"How to host salon gatherings",
"How to receive guests politely",
"How to engage in polite conversation",
"How to avoid controversial topics",
"How to listen more than speak",
"How to navigate court hierarchy",
"How to recognize rank instantly",
"How to yield precedence correctly",
"How to curtsy to different ranks",
"How to behave at royal court",
"How to attend balls gracefully",
"How to dance minuets correctly",
"How to engage in polite flirtation",
"How to avoid scandalous behavior",
"How to maintain reputation carefully",
"How to manage rumors",
"How to respond to gossip",
"How to build social alliances",
"How to maintain patronage relationships",
"How to receive compliments gracefully",
"How to give compliments properly",
"How to send invitations correctly",
"How to decline invitations politely",
"How to manage romantic attention safely",
"How to interpret intentions discreetly",
"How to attend theater performances",
"How to behave in opera boxes",
"How to attend religious services socially",
"How to appear at court ceremonies",
"How to participate in festivals",
"How to attend funerals appropriately",
"How to maintain mourning etiquette",
"How to participate in charity events",
"How to sponsor artists or musicians",
"How to host musical evenings",
"How to manage salon conversation flow",
"How to avoid speaking too much",
"How to protect personal reputation",
"How to navigate jealousy in salons",
"How to manage rivals gracefully",
"How to maintain discretion in relationships",
"How to avoid political entanglement",
"How to recognize dangerous social situations",
"How to exit conversations gracefully",
"How to maintain composure under scrutiny",
"How to handle embarrassment publicly",
"How to maintain silence when needed",
"How to control emotional expression",
"How to maintain dignity in conflict",
"How to behave at aristocratic gatherings",
"How to manage seating arrangements",
"How to observe etiquette rules strictly",
"How to maintain presence in elite society",
"How to survive court intrigue socially",

# HOUSEHOLD MANAGEMENT (241–300)

"How to supervise household staff",
"How to assign domestic duties",
"How to inspect cleaning quality",
"How to review kitchen operations",
"How to approve meals",
"How to manage pantry supplies",
"How to inspect wine cellar",
"How to oversee laundry operations",
"How to manage linen inventory",
"How to inspect guest rooms",
"How to prepare home for visitors",
"How to oversee servant discipline",
"How to manage household expenses",
"How to review accounts",
"How to authorize purchases",
"How to manage estate correspondence",
"How to supervise repairs",
"How to inspect furniture condition",
"How to manage decorative arrangements",
"How to oversee garden maintenance",
"How to inspect carriage readiness",
"How to manage travel arrangements",
"How to organize household events",
"How to host dinner parties",
"How to plan menus",
"How to supervise table settings",
"How to manage servants’ uniforms",
"How to enforce cleanliness standards",
"How to manage household reputation",
"How to coordinate social obligations",
"How to oversee gift exchanges",
"How to manage invitations lists",
"How to maintain household order",
"How to inspect storage rooms",
"How to manage firewood supply",
"How to supervise lighting supplies",
"How to oversee security of valuables",
"How to manage household keys",
"How to resolve servant disputes",
"How to evaluate staff performance",
"How to conduct weekly inspections",
"How to maintain seasonal household rhythm",
"How to manage household rituals",
"How to prepare for hosting events",
"How to coordinate household logistics",
"How to maintain elegant domestic environment",
"How to ensure guest comfort",
"How to manage household cleanliness",
"How to maintain organization systems",
"How to supervise embroidery work",
"How to inspect textile storage",
"How to maintain household aesthetics",
"How to prepare ceremonial rooms",
"How to manage household discipline subtly",
"How to maintain calm authority",
"How to oversee daily routines",
"How to ensure smooth household operation",

# CREATIVE ARTS & CULTURAL SKILLS (301–360)

"How to play harpsichord",
"How to practice piano technique",
"How to sing in tune",
"How to read musical notation",
"How to compose simple melodies",
"How to perform in salons",
"How to dance minuets",
"How to learn ballet basics",
"How to sketch portraits",
"How to draw still life",
"How to paint watercolors",
"How to study color theory",
"How to copy classical paintings",
"How to appreciate sculpture",
"How to design embroidery patterns",
"How to create lace designs",
"How to knit decorative items",
"How to weave ornamental fabrics",
"How to arrange flowers artistically",
"How to understand architectural beauty",
"How to visit art galleries critically",
"How to analyze opera performances",
"How to interpret theater acting",
"How to appreciate poetry recitation",
"How to write light poetry",
"How to translate short passages",
"How to maintain sketchbook",
"How to observe nature aesthetically",
"How to collect botanical samples",
"How to press flowers",
"How to study fashion illustration",
"How to design dresses",
"How to adapt foreign styles",
"How to curate aesthetic objects",
"How to maintain artistic taste",
"How to host cultural discussions",
"How to engage in philosophical salons",
"How to analyze literature critically",
"How to compare artistic schools",
"How to refine personal taste",
"How to understand symbolism in art",
"How to appreciate music emotionally",
"How to recognize composition structure",
"How to develop cultural refinement",

# PERSONAL DISCIPLINE & EMOTIONAL CONTROL (361–420)

"How to maintain emotional composure",
"How to suppress anger in public",
"How to hide disappointment",
"How to manage anxiety gracefully",
"How to maintain patience in social settings",
"How to control facial expressions",
"How to regulate tone of voice",
"How to remain silent strategically",
"How to avoid impulsive speech",
"How to maintain dignity under criticism",
"How to endure social pressure",
"How to manage boredom gracefully",
"How to maintain self-control in salons",
"How to avoid emotional excess",
"How to practice daily reflection",
"How to maintain gratitude practice",
"How to cultivate humility",
"How to manage jealousy internally",
"How to avoid public emotional exposure",
"How to maintain calm under scrutiny",
"How to recover from embarrassment",
"How to remain poised under attention",
"How to handle compliments without vanity",
"How to accept criticism gracefully",
"How to maintain discretion in feelings",
"How to manage romantic emotions",
"How to avoid scandal through behavior",
"How to protect personal reputation emotionally",
"How to maintain consistency in behavior",
"How to observe oneself critically",
"How to refine habits over time",
"How to manage stress in elite life",
"How to maintain discipline in routine",
"How to avoid gossip participation",
"How to control curiosity appropriately",
"How to manage disappointment privately",
"How to maintain optimism socially",
"How to endure isolation in elite life",
"How to maintain self-worth quietly",
"How to balance duty and desire",
"How to remain composed in conflict",
"How to maintain elegance under stress",
"How to avoid reactive behavior",
"How to regulate personal energy",
"How to maintain inner stability",

# LONG-TERM STRATEGY / LIFE MANAGEMENT (421–500)

"How to maintain family alliances",
"How to navigate marriage negotiations",
"How to manage dowry expectations",
"How to evaluate suitors discreetly",
"How to secure advantageous marriage",
"How to protect personal autonomy within marriage",
"How to manage estate inheritance issues",
"How to maintain wealth preservation",
"How to build patronage networks",
"How to secure long-term social position",
"How to manage reputation across decades",
"How to adapt to changing court politics",
"How to maintain influence indirectly",
"How to avoid political entanglement risks",
"How to cultivate powerful friendships",
"How to maintain correspondence networks",
"How to ensure children's future status",
"How to manage household succession",
"How to preserve family honor",
"How to navigate scandals long-term",
"How to recover reputation if damaged",
"How to adapt to widowhood if needed",
"How to manage financial independence carefully",
"How to oversee estates indirectly",
"How to support charitable patronage",
"How to maintain cultural relevance",
"How to track fashion evolution",
"How to adjust identity over time",
"How to maintain resilience in shifting status",
"How to manage aging in elite society",
"How to preserve dignity over lifespan",
"How to avoid dependency on others",
"How to maintain intellectual development lifelong",
"How to cultivate lifelong refinement",
"How to stay relevant in salon culture",
"How to mentor younger relatives",
"How to pass on etiquette knowledge",
"How to build lasting legacy",
"How to maintain adaptability",
"How to manage travel between estates",
"How to maintain multiple residences",
"How to coordinate household transitions",
"How to secure long-term financial stability",
"How to navigate inheritance disputes",
"How to preserve social capital",
"How to maintain alliances across generations",
"How to prepare for political shifts",
"How to maintain influence without exposure",
"How to balance tradition and change",
"How to sustain elite identity across life"
]
        hm_pp = [

# CLASSICAL EDUCATION & INTELLECTUAL FOUNDATIONS (1–80)

"How to read Latin fluently",
"How to translate classical texts",
"How to memorize Roman history",
"How to analyze Greek philosophy",
"How to write formal Latin prose",
"How to read Cicero with understanding",
"How to interpret Aristotle's logic",
"How to study rhetoric principles",
"How to construct persuasive arguments",
"How to debate in formal settings",
"How to summarize philosophical treatises",
"How to write structured essays",
"How to read Enlightenment philosophy",
"How to critique political theory",
"How to understand natural law",
"How to study metaphysics basics",
"How to follow scientific discourse",
"How to interpret mathematical treatises",
"How to apply geometry principles",
"How to calculate basic astronomy",
"How to read maps and atlases",
"How to understand world geography",
"How to memorize dynastic histories",
"How to analyze military history",
"How to study ancient warfare",
"How to understand economic theory basics",
"How to read legal codes",
"How to interpret contracts",
"How to understand property law",
"How to study theology systematically",
"How to interpret religious doctrine",
"How to read scripture critically",
"How to follow court gazettes",
"How to understand diplomatic correspondence",
"How to write formal letters",
"How to structure administrative documents",
"How to maintain personal journals",
"How to record observations clearly",
"How to write memoir-style notes",
"How to summarize readings effectively",
"How to manage correspondence archives",
"How to read multiple languages passively",
"How to recognize classical references",
"How to identify rhetorical devices",
"How to analyze poetry structure",
"How to appreciate epic literature",
"How to understand symbolism in art",
"How to interpret historical sources",
"How to cross-check narratives",
"How to assess credibility of accounts",
"How to form independent judgment",
"How to engage in salon intellectual debate",
"How to listen critically in discussion",
"How to avoid logical fallacies",
"How to construct syllogisms",
"How to develop analytical thinking",
"How to synthesize complex information",
"How to present reasoned opinions",
"How to write persuasive essays",
"How to defend positions calmly",
"How to adjust arguments to audience",
"How to summarize opposing views",
"How to engage with Enlightenment thinkers",
"How to compare political systems",
"How to evaluate monarchic governance",
"How to analyze republican theory",
"How to understand colonial systems",
"How to read economic reports",
"How to interpret trade data",
"How to evaluate taxation systems",
"How to understand monetary policy basics",

# COURTLY BEHAVIOR & SOCIAL ETIQUETTE (81–160)

"How to enter court correctly",
"How to greet nobility properly",
"How to bow or nod appropriately",
"How to manage formal introductions",
"How to address royalty correctly",
"How to navigate court hierarchy",
"How to recognize rank instantly",
"How to observe precedence rules",
"How to behave at royal audiences",
"How to maintain composure at court",
"How to speak in formal tone",
"How to avoid political missteps",
"How to engage in polite conversation",
"How to avoid controversial topics",
"How to listen more than speak",
"How to manage reputation carefully",
"How to avoid scandal",
"How to interpret court gossip",
"How to respond to rumors",
"How to build alliances at court",
"How to maintain patron relationships",
"How to navigate rival factions",
"How to attend balls properly",
"How to perform court dances",
"How to manage seating arrangements",
"How to attend banquets correctly",
"How to use proper table etiquette",
"How to host formal dinners",
"How to receive guests",
"How to send invitations",
"How to decline invitations politely",
"How to manage correspondence etiquette",
"How to handle diplomatic introductions",
"How to attend religious ceremonies",
"How to behave in opera boxes",
"How to attend theater performances",
"How to participate in salons",
"How to host intellectual gatherings",
"How to moderate conversation flow",
"How to avoid dominance in conversation",
"How to respond to insults gracefully",
"How to manage embarrassment publicly",
"How to maintain dignity under scrutiny",
"How to behave during mourning periods",
"How to observe ceremonial protocols",
"How to follow military court etiquette",
"How to behave during state events",
"How to participate in festivals",
"How to manage romantic attention discreetly",
"How to avoid dueling situations",
"How to de-escalate conflict",
"How to navigate political conversations safely",
"How to maintain neutrality in disputes",
"How to manage public perception",
"How to behave during official visits",
"How to interpret nonverbal cues",
"How to maintain controlled facial expression",
"How to adjust tone for status",
"How to recover from social mistakes",
"How to exit conversations gracefully",
"How to maintain elite composure",

# MILITARY SCIENCE & PHYSICAL ARTS (161–240)

"How to march troops in formation",
"How to command infantry units",
"How to read battlefield terrain",
"How to build fortifications",
"How to design defensive positions",
"How to understand artillery deployment",
"How to calculate cannon trajectories",
"How to supply military units",
"How to manage logistics chains",
"How to conduct reconnaissance",
"How to interpret enemy movement",
"How to plan siege warfare",
"How to defend fortified cities",
"How to conduct naval operations",
"How to navigate ships",
"How to read wind and tide patterns",
"How to coordinate cavalry charges",
"How to maintain discipline under fire",
"How to use muskets effectively",
"How to maintain weapons",
"How to inspect ammunition quality",
"How to organize troop rotations",
"How to manage battlefield communication",
"How to write military reports",
"How to interpret orders accurately",
"How to maintain chain of command",
"How to manage battlefield morale",
"How to treat wounded soldiers",
"How to evacuate casualties",
"How to avoid panic in combat",
"How to conduct drills efficiently",
"How to train recruits",
"How to evaluate troop readiness",
"How to manage camp logistics",
"How to construct temporary shelters",
"How to survive harsh campaigns",
"How to handle cavalry horses",
"How to maintain saddles and gear",
"How to navigate terrain under pressure",
"How to operate military maps",
"How to use compasses",
"How to calculate distances in field",
"How to coordinate allied forces",
"How to plan strategic withdrawals",
"How to analyze enemy strategy",
"How to adapt tactics quickly",
"How to maintain battlefield discipline",
"How to execute orders precisely",
"How to manage intelligence networks",
"How to conduct espionage basics",
"How to interpret intercepted messages",
"How to maintain secrecy in operations",
"How to survive dueling culture",
"How to handle pistols and swords",
"How to fence at basic level",
"How to maintain physical fitness",
"How to endure long marches",

# GOVERNANCE, LAW & STATECRAFT (241–320)

"How to read legal codes",
"How to draft legislation",
"How to interpret court rulings",
"How to understand property law",
"How to manage estates legally",
"How to oversee taxation systems",
"How to evaluate economic policy",
"How to administer local governance",
"How to manage bureaucratic offices",
"How to interpret census data",
"How to oversee public works",
"How to regulate trade routes",
"How to manage tariffs",
"How to negotiate treaties",
"How to conduct diplomacy",
"How to write diplomatic correspondence",
"How to represent sovereign interests",
"How to manage alliances",
"How to resolve disputes between states",
"How to analyze political stability",
"How to manage colonial administration",
"How to oversee military governance",
"How to enforce law and order",
"How to supervise judges",
"How to interpret criminal law",
"How to manage prisons",
"How to understand fiscal policy",
"How to oversee treasury operations",
"How to audit public accounts",
"How to prevent corruption",
"How to manage land ownership records",
"How to resolve inheritance disputes",
"How to oversee feudal obligations",
"How to manage vassal relationships",
"How to evaluate petitions",
"How to respond to grievances",
"How to manage royal decrees",
"How to implement administrative reforms",
"How to supervise regional governors",
"How to collect taxes efficiently",
"How to manage food supply chains",
"How to prevent famine crises",
"How to regulate guilds",
"How to manage labor systems",
"How to oversee infrastructure development",
"How to manage transportation systems",
"How to supervise postal systems",
"How to regulate printing presses",
"How to control information flow",
"How to manage censorship policies",
"How to interpret intelligence reports",
"How to maintain internal security",
"How to prevent uprisings",
"How to negotiate with elites",
"How to manage court factions",

# ECONOMICS, FINANCE & MANAGEMENT (321–380)

"How to manage estate income",
"How to calculate rents",
"How to oversee agricultural production",
"How to evaluate market prices",
"How to manage investments",
"How to assess trade opportunities",
"How to understand banking systems",
"How to issue credit",
"How to manage debt",
"How to track expenditures",
"How to plan household budgets",
"How to manage luxury spending",
"How to evaluate asset value",
"How to negotiate contracts",
"How to manage commercial ventures",
"How to oversee merchant activity",
"How to regulate pricing",
"How to understand supply and demand",
"How to manage warehouse inventory",
"How to supervise trade caravans",
"How to evaluate shipping risks",
"How to insure goods informally",
"How to manage currency exchange",
"How to detect fraud",
"How to prevent financial loss",
"How to audit accounts",
"How to manage servants’ wages",
"How to supervise estate workers",
"How to calculate agricultural yield",
"How to manage land productivity",
"How to improve estate efficiency",
"How to diversify income sources",
"How to manage taxation burdens",
"How to handle financial crises",
"How to restructure debt",
"How to invest in infrastructure",
"How to manage luxury assets",
"How to evaluate rare commodities",
"How to manage inheritance distribution",
"How to plan long-term wealth",
"How to maintain liquidity",
"How to avoid financial speculation risks",
"How to assess economic trends",
"How to interpret trade reports",
"How to manage inflation impacts",
"How to handle credit networks",
"How to manage patronage expenses",
"How to control household staff costs",
"How to oversee procurement",
"How to manage contracts efficiently",
"How to handle financial negotiations",
"How to evaluate business partners",
"How to ensure estate profitability",

# PERSONAL DISCIPLINE, CULTURE & LONG-TERM STRATEGY (381–500)

"How to maintain daily discipline",
"How to structure morning routines",
"How to manage personal correspondence",
"How to cultivate intellectual habits",
"How to maintain reading schedules",
"How to practice reflective writing",
"How to improve memory retention",
"How to manage time efficiently",
"How to prioritize obligations",
"How to avoid procrastination",
"How to maintain physical fitness",
"How to regulate diet moderately",
"How to manage sleep cycles",
"How to maintain composure under stress",
"How to control emotional expression",
"How to avoid impulsive decisions",
"How to evaluate long-term consequences",
"How to plan career advancement",
"How to cultivate influential relationships",
"How to maintain reputation over decades",
"How to navigate courtly politics long-term",
"How to avoid scandals strategically",
"How to recover from political setbacks",
"How to adapt to regime changes",
"How to maintain loyalty networks",
"How to mentor younger allies",
"How to build legacy systems",
"How to manage historical reputation",
"How to document personal achievements",
"How to curate personal archives",
"How to plan succession of estates",
"How to manage dynastic continuity",
"How to secure family alliances",
"How to evaluate marriage alliances strategically",
"How to guide children’s education",
"How to maintain aristocratic identity",
"How to adapt to Enlightenment reforms",
"How to preserve tradition while modernizing",
"How to manage philosophical shifts",
"How to engage with scientific progress",
"How to evaluate technological innovation",
"How to maintain relevance in changing world",
"How to anticipate political upheaval",
"How to prepare for war and peace cycles",
"How to manage long-term security",
"How to sustain influence across generations",
"How to balance public duty and private life",
"How to maintain resilience in adversity",
"How to build personal autonomy within hierarchy",
"How to sustain elite status across life",
"How to survive and adapt to historical change",
"How to maintain control over personal destiny"
]
        x=randint(0,3)
        if status=="wealth" or status=="great wealth":
            if gender==m:
                for i in range(x):
                    process_project.append(hm_pp[randint(0,len(hm_pp)-1)])
            else:
                for i in range(x):
                    process_project.append(hf_pp[randint(0,len(hf_pp)-1)])
        else:
            if gender==m:
                for i in range(x):
                    process_project.append(lm_pp[randint(0,len(lm_pp)-1)])
            else:
                for i in range(x):
                    process_project.append(lm_pp[randint(0,len(lm_pp)-1)])

        o=randint(0,3)
        if o<=1 and injection_activated:
            if Geno=="He":
                long_term_project= dad["Goals"]["Long-Term"]
            else:
                long_term_project= mom["Goals"]["Long-Term"]
        
        character_code["Goals"]["Long-Term"]=long_term_project
        character_code["Goals"]["Process"]=[process_project]


        if gender==m:
            ideal_life=ideal_lives_m[randint(0,254)]
        else:
            ideal_life = ideal_lives_f[randint(0, 229)]

        o=randint(0,3)
        if o<=1 and injection_activated:
            if Geno=="He":
                ideal_life= dad["Fantasies"][1]
            else:
                ideal_life= mom["Fantasies"][1]
        

        character_code["Fantasies"]=[fantasy,ideal_life]

        ## Title
        if status=="Aristocracy":
            if gender==m:
                title="Lord"
            else:
                title="Lady"
        else:
            title=""
        character_code["Basic Info"]["Title"]=title


        beards = [
            "simple moustache",
            "sideburns",
            "mutton chops",
            "Chinstrap beard",
            "Chinstrip",
            "Stubble",
            "Van Dyke",
            "Goatee",
            "Ducktail beard",
            "Circle beard",
            "Box beard",
            "Anchor beard",
            "Winnfield beard",
            "Gunslinger beard",
            "imperial beard",
            "Garibaldi beard",
            "verdi beard",
            "soul patch",
            "square beard",
            "chin curtain",
            "chevron mustache",
            "handlebar mustache",
            "pencil mustache",
            "horseshoe mustache",
            "pyramid mustache"
        ] #225
        num=randint(0,100)

        if gender==m and age>16:
            if status=="extreme poverty" or status=="poverty":
                if num<70:
                    beard=beards[randint(0,len(beards)-1)]
                else:
                    beard= "no beard"
            elif status=="unreliable comfort" or status=="comfort":
                if num<50:
                    beard=beards[randint(0,len(beards)-1)]
                else:
                    beard= "no beard"
            else:
                if num<20:
                    beard=beards[randint(0,len(beards)-1)]
                else:
                    beard= "no beard"
        else:
            beard="no beard"

        character_code["Appearance"]["Beard"]=beard
        
        if injection_activated:
            o=randint(0,2)
            if o!=2:
                if o==1:
                    regional_quirk=dad["Appearance"]["Regional Quirk"]
                else:
                    regional_quirk=mom["Appearance"]["Regional Quirk"]
            else:
                regional_quirk=source_genes["regional physical quirks"][randint(0,len(source_genes["regional physical quirks"])-1)]
        else:
            regional_quirk=source_genes["regional physical quirks"][randint(0,len(source_genes["regional physical quirks"])-1)]
        
        character_code["Appearance"]["Regional Quirk"]=regional_quirk


        # Traumas

        all_traumas = [
    # Childhood emotional abuse / coercive family dynamics
    "being repeatedly told they are worthless by a parent",
    "being mocked for crying by a caregiver",
    "being blamed for a parent's anger",
    "being told their memories were fake by a caregiver",
    "being threatened with abandonment by a parent",
    "being called disgusting by a caregiver",
    "being humiliated in front of siblings by a parent",
    "being given the silent treatment by a parent for days",
    "being forced to apologize for things they did not do",
    "being compared unfavorably to a sibling every day",
    "being told to keep family secrets under threat",
    "being used as a messenger between fighting parents",
    "being forced to comfort an unstable parent",
    "being made responsible for a theynger sibling's safety",
    "being accused of lying whenever they reported harm",
    "being told no one would believe they",
    "being locked out of the house by a parent",
    "being punished for showing emotion",
    "being terrorized by unpredictable yelling",
    "being treated as the family scapegoat",
    "being treated as the family mediator",
    "being made to parent their own parent",
    "being forced to watch a parent break household objects",
    "being repeatedly disciplined with threats of violence",
    "being told their body belonged to the family",

    # Childhood physical abuse
    "being slapped by a parent",
    "being hit with a belt by a caregiver",
    "being punched by a family member",
    "being shoved into a wall by a caregiver",
    "being shaken violently by a parent",
    "being burned with a hot object by a caregiver",
    "being forced to kneel for punishment",
    "being made to stand in painful positions as punishment",
    "being choked by a family member",
    "being thrown onto a bed or floor by a parent",
    "being hit on the head during punishment",
    "being grabbed hard enough to bruise by a caregiver",
    "being dragged by the arm by a parent",
    "being deprived of food as punishment",
    "being deprived of sleep as punishment",
    "being locked in a closet as punishment",
    "being tied up or restrained at home as punishment",
    "being forced into freezing or extreme heat as punishment",
    "being made to fear bodily harm from a caregiver",
    "being hurt while adults laughed",

    # Childhood neglect
    "being left alone overnight",
    "being denied adequate food at home",
    "being denied clean clothes",
    "being denied medical care for injuries",
    "being denied dental care for years",
    "being left in soiled conditions",
    "being forgotten at school pickup",
    "being left with unsafe babysitters",
    "being left to care for theirself while ill",
    "being left without utilities at home",
    "being left without supervision around danger",
    "being denied a safe place to sleep",
    "being ignored after saying they were hurt",
    "being unfed until late evening",
    "being repeatedly forgotten in public",
    "being abandoned with strangers",
    "being denied emotional comfort after injury",
    "being expected to raise theirself",
    "being made invisible in their own home",
    "being deprived of hygiene for long periods",

    # Domestic violence / partner abuse
    "being slapped by a partner during an argument",
    "being shoved into furniture by a partner",
    "being choked by a partner",
    "being threatened with a weapon by a partner",
    "being isolated from friends by a partner",
    "being monitored constantly by a partner",
    "being controlled through money by a partner",
    "being forced to share passwords with a partner",
    "being prevented from leaving the house by a partner",
    "being stalked by an ex-partner",
    "being pressured into sex by a partner",
    "being sexually assaulted by a partner",
    "being gaslit about physical violence by a partner",
    "being threatened with child custody loss by a partner",
    "being threatened with self-harm if they left a partner",
    "being humiliated publicly by a partner",
    "being sabotaged professionally by a partner",
    "being forced to account for every minute of their day by a partner",
    "being denied sleep by a partner's harassment",
    "being forced to reconcile after abuse",

    # School / peer / social violence
    "being violently bullied every day at school",
    "being bullied with personal threats and doxxing",
    "being mocked for their body in front of the class",
    "being sexually harassed by a classmate",
    "being sexually harassed by a teacher",
    "being assaulted in a school hallway",
    "being hazed during initiation into a sports team",
    "being humiliated by a coach in front of teammates",
    "being physically punished by a teacher",
    "being falsely accused of cheating and publicly shamed",
    "being ostracized by an entire peer group",
    "being threatened after reporting bullying",
    "being locked in a locker room as a prank",
    "being trapped in a bathroom while peers laughed",
    "being forced to fight another student",
    "being jumped by a group of students after school",
    "being extorted for money",
    "being targeted for racism at school",
    "being targeted for homophobia at school",

    # Medical / surgical / reproductive trauma
    "being told they might die during surgery and waking disoriented in recovery",
    "waking up during a medical procedure and being unable to move",
    "being restrained for an involuntary medical intervention",
    "being misdiagnosed for years while symptoms worsened",
    "being dismissed by doctors until a condition became severe",
    "being subjected to repeated invasive exams without adequate explanation",
    "being diagnosed with a life-threatening illness unexpectedly",
    "being told a baby had no heartbeat during pregnancy",
    "experiencing an emergency cesarean section with fear of death",
    "having a traumatic childbirth with severe tearing or hemorrhage",
    "having a newborn taken to intensive care immediately after birth",
    "losing fertility after emergency treatment",
    "having a limb amputated after infection or injury",
    "being intubated and waking with panic and confusion",
    "being revived after cardiac arrest",
    "being told they had cancer and starting aggressive treatment",
    "being physically restrained during psychiatric hospitalization",
    "being involuntarily committed after a crisis",
    "being denied pain medication while in severe pain",
    "being subjected to repeated painful wound care",

    # Accidents / disasters / environmental trauma
    "being in a carriage crash that caused a death",
    "being in a train crash that trapped they in the wagon",
    "being hit by a drunk horseman",
    "being pinned under debris after a building collapse",
    "being trapped in a burning building",
    "surviving a house fire that destroyed their home",
    "being caught in a severe flood",
    "being swept by a flash flood",
    "being in an earthquake that caused building collapse",
    "being in a tornado that destroyed their neighborhood",
    "being caught in a wildfire evacuation with nowhere to go",
    "being stranded during a hurricane",
    "being trapped somewhere for hours",
    "falling from significant height and fearing death",
    "being involved in a workplace explosion",
    "being in a train derailment",
    "being in an emergency with severe turbulence or evacuation",
    "witnessing a fatal industrial accident",
    "being buried under snow in an avalanche",
    "surviving a sinkhole collapse",

    # War / conflict / captivity
    "being shelled while sheltering with civilians",
    "watching their home bombed during war",
    "being forced to flee their country as a refugee",
    "being separated from their family during evacuation",
    "being detained at a border or checkpoint for days",
    "being held in a prison camp",
    "being tortured during captivity",
    "witnessing executions in a conflict zone",
    "seeing child soldiers recruited or killed",
    "being trapped under siege without food or water",
    "being kidnapped for ransom",
    "being used as a human shield",
    "being interrogated under threat",
    "being taken hostage in a robbery or political event",
    "being forced to hide from armed attackers",
    "witnessing mass casualties after an attack",
    "losing their home to wartime destruction",
    "being displaced to a refugee camp",
    "being trafficked across borders",
    "being forced to live under occupation with constant fear",

    # Community violence / crime / witness trauma
    "witnessing a murder in person",
    "witnessing someone being stabbed on the street",
    "witnessing a shooting in their neighborhood",
    "being robbed at gunpoint",
    "being victim to horsetheft",
    "being assaulted by a stranger in public",
    "being followed home by a stranger at night",
    "being kidnapped and released",
    "being held down during a gang assault",
    "seeing a family member stabbed or shot",
    "finding a dead body unexpectedly",
    "finding a loved one after suicide",
    "witnessing domestic violence against a neighbor",
    "witnessing police violence against someone nearby",
    "being caught in crossfire",
    "being extorted by criminals",
    "having their home burglarized while they were inside",
    "being threatened with a knife",
    "being chased by an aggressive attacker",
    "being targeted in an execution",

    # Workplace trauma / exploitation
    "being sexually harassed by a supervisor",
    "being bullied and publicly humiliated by a manager",
    "being screamed at in front of coworkers every week",
    "being forced to work unpaid overtime under threat",
    "being trapped in a toxic workplace with constant harassment",
    "being retaliated against after reporting abuse at work",
    "being blamed for a coworker's misconduct",
    "being assaulted by a customer or client",
    "being stalked by a coworker",
    "being threatened with termination for refusing unsafe work",
    "being denied medical leave after injury",
    "being injured because of ignored safety rules",
    "being pressured to stay silent after witnessing fraud",
    "being fired after disclosing disability",
    "being discriminated against at work for race or gender",
    "being isolated from the team by office gossip",
    "being forced to choose between safety and employment",
    "being trapped in a job because of debt or visa dependence",
    "being manipulated by a cult-like employer",
    "being coerced into unlawful actions by a superior",

    # Financial / housing / survival trauma
    "being evicted in the middle of winter",
    "being homeless after a sudden job loss",
    "sleeping in the streets for weeks",
    "living in a shelter because of domestic violence",
    "being unable to afford medication",
    "going hungry because there was no money for food",
    "having utilities shut off repeatedly",
    "being scammed out of their life savings",
    "having their bank storage drained by an abuser",
    "being trapped in debt bondage",
    "being forced to live in unsafe housing with mold or pests",
    "watching foreclosure destroy their family home",
    "being unable to pay for emergency care",
    "being repeatedly denied housing because of discrimination",
    "being displaced by a landlord's retaliation",
    "being separated from pets",
    "having their belongings destroyed",
    "being forced to move constantly",
    "being exposed to extreme poverty with chronic fear",
    "being robbed of wages by an employer",

    # Substance-related trauma in the home
    "growing up with a parent who overdosed repeatedly",
    "finding a parent unconscious from alcohol intoxication",
    "being driven by an intoxicated caregiver as a child",
    "being neglected because adults were high or drunk",
    "being threatened by an intoxicated parent",
    "witnessing violent arguments fueled by substance use",
    "being blamed for a parent's addiction relapse",
    "being abandoned at home while caregivers used drugs",
    "being exposed to drug dealing in their home",
    "being forced to care for siblings while adults were intoxicated",
    "being injured because a caregiver was intoxicated",
    "living in constant fear of a parent's next overdose",
    "being used as a lookout in a drug house",
    "being pressured to hide a parent's addiction from authorities",
    "being hurt while trying to stop a substance-related crisis",
    "finding needles or drug paraphernalia where children could reach them",
    "having their home raided because of another person's addiction",
    "watching a sibling spiral into addiction",
    "losing a parent to overdose",
    "losing a loved one to overdose",

    # Religious / cult / ideological abuse
    "being told they were evil for normal childhood behavior",
    "being forced into confession for thoughts they never acted on",
    "being shamed publicly in a religious setting",
    "being threatened with hell for disobedience",
    "being isolated from outsiders by a closed group",
    "being coerced into unpaid labor for a religious leader",
    "being manipulated by a cult leader's authority",
    "being pressured into conversion against their will",
    "being disowned for leaving a religion",
    "being sexually abused by a religious authority",
    "being told illness was caused by sin",
    "being forbidden to seek medical treatment for religious reasons",
    "being controlled through fear of supernatural punishment",
    "being sent to abusive conversion therapy",
    "being forced to repent after being assaulted",
    "being ostracized by a faith community",
    "being taught to mistrust their own perceptions as spiritual failure",
    "being required to report private thoughts to leaders",
    "being publicly disciplined in front of a congregation",
    "being recruited into a high-control group as a vulnerable teen",

    # Identity-based trauma / discrimination
    "being assaulted for their race",
    "being harassed for their religion",
    "being fired for being pregnant",
    "being rejected by family for their sexual orientation",
    "being bullied for their gender expression",
    "being denied care because of disability",
    "being mocked for a stutter or speech difference",
    "being told their accent made they less intelligent",
    "being profiled by police because of their skin color",
    "being harassed in public because of their clothing",
    "being denied housing because of their ethnicity",
    "being excluded from school activities for their disability",
    "being threatened for speaking their native language",
    "being attacked for wearing religious clothing",
    "being humiliated by a doctor because of their body size",
    "being shamed for infertility or miscarriage",
    "being denied respect or safety",
    "being outed without consent",
    "being rejected by a community for being adopted",
    "being targeted because of being an immigrant",

    # Grief / loss / bereavement trauma
    "finding a parent dead unexpectedly",
    "finding a sibling dead unexpectedly",
    "finding a partner after suicide",
    "watching someone drown and being unable to save them",
    "losing a child suddenly",
    "losing a spouse to a sudden heart attack",
    "losing multiple family members in a short period",
    "seeing a loved one die in the hospital after prolonged suffering",
    "being unable to attend a funeral because of conflict or distance",
    "being left with unresolved guilt after a death",
    "finding out about a death through a phone call",
    "being present when a loved one took their last breath",
    "losing a baby during pregnancy",
    "losing a friend to murder",
    "losing an entire support network after disaster",
    "having no one to help after a major bereavement",
    "being forced to identify a body",
    "being left with traumatic reminders after a death",
    "watching someone deteriorate from a terminal illness",
    "losing a pet in a violent or sudden way",

    # Traumatic restraint / confinement / loss of control
    "being handcuffed when they were not violent",
    "being restrained by police",
    "being placed in seclusion as punishment",
    "being locked in a room by staff or family",
    "being unable to escape a moving vehicle",
    "being trapped in a flooded basement",
    "being held down for a medical procedure without adequate explanation",
    "being confined in a small space during punishment",
    "being kidnapped and unable to contact anyone",
    "being held against their will by someone they trusted",
    "being trapped in a malfunctioning lift",
    "being unable to move because of injury after a fall",
    "being immobilized by panic during an assault",
    "being forced to stay in an unsafe house due to threats",
    "being unable to leave a partner because of coercion",
    "being detained without clear reason",
    "being isolated from communication for days",
    "being told they had no rights while restrained",
    "being left in a locked vehicle in dangerous heat",
    "being shut in a bathroom or closet as punishment",


    # Other specific traumatic events
    "being bitten seriously by a dog as a child",
    "being attacked by a swarm of bees or wasps",
    "being mauled by an animal",
    "being trapped in a cave or tunnel collapse",
    "being electrocuted in a hazardous accident",
    "being exposed to toxic fumes at work",
    "being poisoned by contaminated food or water",
    "being struck by lightning",
    "being on a boat that nearly sank",
    "being stranded at sea",
    "being lost in the wilderness overnight",
    "being trapped in an underground mine accident",
    "being hit by debris during a storm",
    "being seriously injured in a sports collision",
    "having a terrifying near-drowning experience",
    "witnessing a suicide attempt in real time",
    "being involved in a riot or stampede",
    "being trampled in a crowd surge",
    "being trapped in a vehicle fire",
    "being exposed to repeated traumatic news footage after a disaster",
    "being pressed into naval service by a press gang",
    "being flogged aboard a warship for disobedience",
    "being forced to work as a powder monkey during cannon fire",
    "being trapped below deck during a ship fire",
    "being confined on a prison hulk in a harbor",
    "being shipwrecked on a frozen coast",
    "being lost at sea for days without water",
    "being held captive by privateers",
    "being captured by pirates and stripped of belongings",
    "being marooned on an uninhabited island",
    "being forced to sign on for a dangerous voyage",
    "being denied medical care on a crowded ship",
    "being beaten by a ship captain",
    "being locked in the hold as punishment",
    "being thrown overboard for resisting orders",
    "surviving scurvy on a long sea crossing",
    "witnessing a sailor crushed by rigging",
    "being dragged into service at a port tavern",
    "being sold from one ship owner to another",
    "being stranded in a foreign port without money",
    "being whipped in the square by order of a magistrate",
    "being locked in the stocks for public punishment",
    "being pilloried in the market square while crowds jeered",
    "being branded with a hot iron as punishment",
    "being mutilated as a criminal sentence",
    "being confined in a dungeon without light",
    "being held in a filthy gaol with disease",
    "being sentenced to hard labor on a road gang",
    "being transported to a penal colony across the sea",
    "being forced to wear a punishment collar",
    "being publicly humiliated by clerical authorities",
    "being fined into destitution by local officials",
    "being arrested for vagrancy and beaten in custody",
    "being tortured for a confession",
    "being threatened with execution for dissent",
    "being stripped and searched by soldiers",
    "being imprisoned for debt",
    "being chained to other prisoners during transport",
    "being denied food in a holding cell",
    "being left to freeze in a stone jail",
    "being beaten by a parent for minor mistakes",
    "being starved as discipline in a household",
    "being locked in a cellar by family members",
    "being forced to sleep on a floor in winter",
    "being denied shoes or warm clothing by caretakers",
    "being sold into service by a desperate family",
    "being separated from siblings and sent away",
    "being used as unpaid labor in a large house",
    "being forced to care for theynger children alone",
    "being made to watch a parent be flogged",
    "being forced to witness a parent's arrest",
    "being abandoned by caregivers during illness",
    "being locked out of the house overnight",
    "being blamed for a family's poverty",
    "being made to beg in public for the household",
    "being given to relatives who mistreated they",
    "being forced into marriage against their will",
    "being beaten by a spouse in a marriage arranged for money",
    "being denied control over their own labor earnings",
    "being humiliated daily by in-laws",
    "being apprenticed to a cruel master craftsman",
    "being beaten in an apprenticeship workshop",
    "being forced to work before dawn every day",
    "being denied rest during harvest labor",
    "being bound to a term of service they could not escape",
    "being sold as domestic labor in a wealthy home",
    "being sent to work in a textile mill-like manufactory",
    "being punished for speaking out of turn to a master",
    "being denied food until tasks were completed",
    "being made to sleep in a stable or loft",
    "being ordered to carry heavy loads as a child",
    "being exposed to dangerous tools without instruction",
    "being cut or scarred in a workshop accident",
    "being forced to work while feverish",
    "being trapped in an employer's household",
    "being threatened with beating for minor mistakes",
    "being treated as property rather than a child",
    "being separated from home to serve strangers",
    "being sexually exploited by an employer",
    "being overworked until collapse",
    "being captured and sold into the Atlantic slave trade",
    "being separated from family during a slave sale",
    "being whipped on a plantation",
    "being branded as an enslaved person",
    "being forced to labor in sugar cane fields",
    "being forced to labor in tobacco fields",
    "being forced to labor in cotton fields",
    "being punished in public to terrorize others",
    "being transported in chains across the ocean",
    "being denied literacy to keep they controlled",
    "being raped by an enslaver",
    "being sold away from their spouse",
    "being sold away from their children",
    "being confined in a slave barracoon",
    "being forced to wear an iron collar",
    "being hunted after escaping bondage",
    "being maimed for resistance",
    "being starved as punishment on a plantation",
    "being forced to witness the sale of relatives",
    "being subject to arbitrary violence by owners",
    "being forced to quarter soldiers in their home",
    "being raped during wartime occupation of a town",
    "being looted by invading troops",
    "being burned out of their home by an army",
    "being conscripted against their will",
    "being forced to march with an army as a camp follower",
    "being left without food during a siege",
    "being shelled during a siege",
    "being trapped in a besieged city",
    "being forced to bury the dead after battle",
    "being drafted into militia service",
    "being mutilated by musket fire",
    "witnessing battlefield amputations without anesthesia",
    "seeing their home destroyed by cannon fire",
    "being captured and held as a prisoner of war",
    "being tortured for military intelligence",
    "being used as a human shield by armed men",
    "being threatened by foreign occupiers",
    "being separated from family during evacuation",
    "surviving a massacre in a contested town",
    "being robbed at knifepoint on a highway",
    "being held hostage by highwaymen",
    "being attacked by a mob in the street",
    "being targeted in a religious riot",
    "being beaten in a tavern brawl",
    "being stabbed during a market dispute",
    "being assaulted by a landlord's men",
    "being extorted by local thugs",
    "being kidnapped for ransom",
    "being threatened with arson by neighbors",
    "being chased by an armed gang",
    "being mugged on a dark road",
    "being falsely accused and beaten by a crowd",
    "being trapped in a burning inn",
    "being struck by a stray bullet or musket ball",
    "being attacked while traveling between towns",
    "being forced to flee a violent neighborhood",
    "being robbed of wages after a fair",
    "being assaulted by a drunken patron",
    "witnessing a murder in public",
    "being forced to confess sins publicly",
    "being publicly shamed from a pulpit",
    "being beaten under religious discipline",
    "being threatened with damnation to control behavior",
    "being excommunicated and shunned",
    "being denied burial rites for their family",
    "being forced into a religious conversion",
    "being accused of witchcraft",
    "being imprisoned during a witch hunt",
    "being tortured over accusations of sorcery",
    "being made to wear signs of shame in temple",
    "being separated from community for heresy",
    "being forced to attend harsh revival meetings",
    "being threatened by clergy for disobedience",
    "being driven from their town for their beliefs",
    "being made to repent publicly for assault",
    "being told their suffering was divine punishment",
    "being banned from worship for social status",
    "being humiliated before a congregation",
    "being ordered to inform on neighbors' beliefs",
    "being subjected to surgery without anesthesia",
    "being bled repeatedly by a physician",
    "being burned with cautery during treatment",
    "being treated by an unclean barber-surgeon",
    "being told a child would not survive an illness",
    "losing a baby during childbirth",
    "having a traumatic childbirth with life-threatening bleeding",
    "being unable to breathe during a pneumonia fever",
    "being quarantined in a pesthouse",
    "being left in a crowded plague ward",
    "being disfigured by smallpox",
    "losing sight after untreated infection",
    "losing a limb to gangrene",
    "being given toxic remedies by a healer",
    "being restrained during a painful procedure",
    "being refused treatment because of class",
    "being left to die during an epidemic",
    "being separated from family during quarantine",
    "being terrified by repeated miscarriages",
    "watching several children die of fever",
    "being evicted from a cottage in winter",
    "being forced into the poorhouse",
    "being starved by lack of harvest",
    "being forced to panhandle for food",
    "being driven from common land by enclosure",
    "being unable to pay rent after a failed crop",
    "being trapped in debt peonage",
    "being cheated out of wages by an employer",
    "being forced to work in freezing weather",
    "being denied relief because of stigma",
    "being separated from family by migration for work",
    "being sent to a workhouse with brutal rules",
    "being compelled to break stones on a road gang",
    "being trapped in a mine collapse",
    "being injured by unsafe factory-like machinery",
    "being poisoned by fumes or smoke at work",
    "being forced to live in overcrowded lodging",
    "being hungry for months during a bad harvest",
    "being unable to keep warm during a hard winter",
    "being punished for begging in public",
    "being thrown from a horse-drawn carriage",
    "being injured in a coach crash on a rough road",
    "being trapped in an overturned cart",
    "being lost in a blizzard on open land",
    "being stranded in a flooded river crossing",
    "being swept away by a swollen river",
    "being caught in a town firestorm",
    "being buried in a collapsed cellar",
    "being trapped in a mine explosion",
    "being struck by lightning while outdoors",
    "being mauled by a wolf or feral dog",
    "being attacked by a bear while traveling",
    "being bitten by a rabid animal",
    "being crushed in a crowd at a festival",
    "being trapped in a collapsing bridge",
    "being thrown into muddy water and nearly drowned",
    "being stranded on a road with no shelter",
    "being exposed to freezing rain without cover",
    "being lost in wilderness for days",
    "being forced to cross dangerous terrain under duress",
    "being publicly stripped of status or title",
    "being mocked as an outcast in the marketplace",
    "being forced to kneel before a nobleman",
    "being denied entry to inns because of rank",
    "being humiliated by an employer in front of peers",
    "being forced to wear signs of disgrace",
    "being banned from their guild or trade",
    "being shamed for illegitimacy",
    "being rejected by their home after scandal",
    "being publicly accused of theft without proof",
    "being forced to witness their property auctioned off",
    "being cursed and driven out of temple",
    "being laughed at while in pain",
    "being treated as disposable because of class",
    "being separated from children through poverty",
    "being forced to marry for family debt",
    "being publicly punished for speaking up",
    "being denied testimony because they were poor",
    "being trapped in a household as a servant with no exit",
    "being forced to surrender possessions under threat",
    "being imprisoned in a filthy galley for months",
    "being gagged and tied during punishment",
    "being forced to stand for hours in the sun as discipline",
    "being denied water during interrogation",
    "being threatened with hanging for petty theft",
    "being executed after a rushed trial",
    "being forced to watch another person's execution",
    "being left among plague corpses",
    "being made to sleep beside livestock for warmth",
    "being burned by a household hearth accident",
    "being scalded by boiling water in a kitchen",
    "being cut by a spinning wheel or loom",
    "being crushed in a mill accident",
    "being trapped under a wagon wheel",
    "being kicked by a horse and left untreated",
    "being dragged on rough roads by a runaway cart",
    "being exposed to gunpowder explosion in a depot",
    "being blinded by lime or ash during conflict",
    "being beaten for stealing bread while starving",
    "being forced to abandon their home during a famine",
    "being sold as a servant during family bankruptcy",
    "being denied inheritance because of their birth",
    "being made to sleep in an unheated attic",
    "being made to sleep in a damp cellar",
    "being forced to clean human waste without protection",
    "being exposed to contagious disease in a crowded ward",
    "being left unattended after a broken bone",
    "being chastised for crying after injury",
    "being controlled by a brutal house steward",
    "being isolated from all familiar people in a foreign city",
    "being forced into a marriage settlement against their wishes",
    "being publicly accused of blasphemy",
    "being denied a proper funeral for a child",
    "being forced to dig mass graves",
    "being stranded in a port during quarantine",
    "being kept awake by bells, screams, or cannon fire",
    "being trapped under rubble after an earthquake",
    "being uprooted by military requisition of their home",
    "being forced to give up livestock to soldiers",
    "being robbed at a toll road by armed men",
    "being forced to deliver a child in a freezing room without help",
    "being denied burial for a spouse after sudden death",
    "being chased by soldiers through the countryside",
    "being confined in a pest house with strangers dying around they",
    "being threatened into silence after witnessing abuse",
    "being made to watch their home inventoried for seizure",
    "being forced to hand over their only livestock to tax collectors",
    "being imprisoned for speaking against a ruler",
    "being abandoned on a road with no food or money",
    "being trapped in a smoke-filled room during a fire",
    "being struck by collapsing masonry in a city street",
    "being forced to work through an amputation or severe injury",
    "being separated from a child sold to another household",
    "being coerced into serving as a servant in a foreign colony",
    "being denied their wages after months of labor",
    "being forced to witness the whipping of their sibling",
    "being driven out by fear of accusation",
    "being kept in chains during transit to another town",
    "being punished with public shaming for refusing a command",
    "being left helpless during a fever while others fled",
]
        traumas=[]
        x=randint(1,5)
        for t in all_traumas:
            n=randint(0,2000)
            if n<4:
                if "a child" in t and age>17:
                    age_it_happened=randint(2,17)
                elif age>1:
                    age_it_happened=randint(2,age)
                else:
                    break
                traumas.append([t,age_it_happened,n]) # format is trauma:[trauma, age it happened, severity] with severity -> 0=barely affected at all, 3=shaken deeply
        character_code["Backstory"]["Trauma"]=traumas

        literacy=""
        x=randint(1,100)
        if "wealth" in networth.lower():
            if x>90:
                literacy="exceptionally educated and literate"
            elif x>60:
                literacy="very well educated and literate"
            elif x>65:
                literacy="mediocre in education and literacy"
            elif x>66:
                literacy="barely literate"
            else:
                literacy="well educated and literate"
        elif "comfort" in networth.lower():
            if x>90:
                literacy="illiterate"
            elif x>60:
                literacy="barely literate"
            elif x>63:
                literacy="well educated and literate"
            else:
                literacy="mediocre in education and literacy"
        else:
            if x>90:
                literacy="mediocre in education and literacy"
            elif x>60:
                literacy="illiterate"
            elif x>61:
                literacy="well educated and literate"
            else:
                literacy="barely literate"
        
        



        # Routine

        routine_lm=[
            "Alehouses",
            "Taverns",
            "Inns",
            "Gin Palaces",
            "Pubs",
            "Unlicensed Shebeens",
            "Sailor's Snuggeries",
            "Dockside Taverns",
            "Market Taverns",
            "Roadside Ordinaries",
            "temple Porches",
            "Wells",
            "Common yards",
            "Pillory areas",
            "Fairgrounds",
            "Racecourse Grounds",
            "Market Squares",
            "Crossroads",
            "Bridge Headings",
            "Cemetery Grounds",
            "Workshop Doorsteps",
            "Quay and Wharf Edges",
            "Mine Headings",
            "Field Gates",
            "Loom Sheds",
            "Construction Sites",
            "Ship Decks",
            "Brothel Districts",
            "Gambling Dens",
            "Fighting Pits",
            "Street Corners",
            "Alleyways",
            "Stables",
            "Lofts",
            "Harvest Fields",
            "their Friend's home",
            "their friend's workplace",
            "hideouts",
            "Canal Wharves",
            "Fairground Stalls",
            "Open-Air Theaters"
        ]
        routine_hm=[
    "Gentlemen’s Clubs",
    "Political Clubs",
    "Literary Societies",
    "Athenaeums",
    "Dining Clubs",
    "Gaming Clubs",
    "Hunting Clubs",
    "Yacht Clubs",
    "Racing Clubs",
    "Scientific Societies",
    "Coffee-Houses",
    "Assembly Rooms",
    "Gardens",
    "Subscription Balls",
    "Masquerade Balls",
    "Opera Houses",
    "Theatres",
    "Concert Halls",
    "Hunting Grounds",
    "Falconry Parks",
    "Cricket Grounds",
    "Squash Courts",
    "Bowling grounds",
    "Gardens of Private Estates",
    "Inns",
    "Private Offices",
    "Auction Houses",
    "Booksellers’ Shops",
    "Print Shops",
    "Art Galleries",
    "Society’s Meeting Rooms",
    "Private Libraries"
]
        routine_lw=[
    "Open Market Squares",
    "Fish Markets",
    "Vegetable Stalls",
    "Flower Markets",
    "Street Vending Spots",
    "Pawnbroker Shops",
    "Auction Marts",
    "Second-Hand Clothes Markets",
    "Bread Lines",
    "Wells",
    "Public Laundries",
    "Communal Kitchens",
    "Shared Courtyards",
    "Spinning Wheels Corners",
    "Dyeing Tubs",
    "Dairy Yards",
    "Seed Exchange Points",
    "Midwives’ Houses",
    "Alehouse Backrooms",
    "Gin Shops",
    "Shebeens",
    "Market Taverns",
    "Inn Kitchens",
    "Inn Stables",
    "Roadside Inns",
    "Public Houses with Ladies’ Rooms",
    "Tea Shops",
    "Coffee House Galleries",
    "temple Porches",
    "temple Yards",
    "Charity School Playgrounds",
    "Almshouse Courtyards",
    "Workhouse Common Rooms",
    "Hospital Waiting Areas",
    "Mission Halls",
    "Nunneries",
    "Benevolent Society Meetings",
    "Fairground Stalls",
    "Puppet Shows",
    "Animal Shows",
    "Open-Air Theaters",
    "Public Gardens",
    "Pleasure Garden Walks",
    "Street Fairs",
    "Public Bathhouses",
    "Laundry Ponds",
    "Street Corners"
]
        routine_hw=[
    "Assembly Rooms",
    "Tea Rooms",
    "Ballrooms",
    "Concert Halls",
    "Opera Houses",
    "Theater Boxes",
    "Lecture Halls",
    "Exhibition Halls",
    "Gardens Pavilions",
    "Gardens",
    "Parks",
    "Street Shops",
    "Garden Market",
    "Toy Shops",
    "Bookshops",
    "Print Shops",
    "Auction Rooms",
    "Tea Gardens",
    "Coffee House Galleries",
    "Tea Houses",
    "Chocolate Houses",
    "Private Tea Rooms",
    "temple Naves",
    "templeyards",
    "Charity School Chapels",
    "Almshouse Chapels",
    "Mission Halls",
    "Female Literary Societies",
    "Salons",
    "Benevolent Society Meetings",
    "Matron’s Circles",
    "Art Galleries",
    "Lecture Halls on Ladies' Topics",
    "Music Rooms",
    "Dancing Academies",
    "Reading Rooms"
]
        routine_lb=[
    "Street Corners",
    "Alleyways",
    "Gutters",
    "Ditches",
    "Cobblestone Slopes",
    "Market Street Edges",
    "Crossroads",
    "Dead Ends",
    "Bridge Arches",
    "Staircase Landings",
    "Roof Terraces",
    "Common Greens",
    "Rubble Piles",
    "Quarry Pits",
    "Sand Pits",
    "Mud Flats",
    "Wastelands",
    "River Banks",
    "Canal Towpaths",
    "Graveyard Grounds",
    "Forest Edges",
    "Dockside Wharves",
    "Mills Gates",
    "Mine Heads",
    "Smithy Yards",
    "Baker’s Ovens",
    "Stables",
    "Tavern Back Alleys",
    "Workshop Doorsteps",
    "Ship Decks",
    "Market Square Edges",
    "Fighting Pits",
    "Public Execution Sites",
    "Fairground Perimeters",
    "Puppet Show Stages",
    "Street Musician Corners",
    "Juggler/Acrobat Stops",
    "Horse Race Viewing Spots",
    "Cockfighting Alleys",
    "Fireworks Viewing Areas",
    "Parade Routes",
    "Card Playing Corners",
    "Marbles Mounds",
    "Thieving Schools",
    "Street Vendor Stands",
    "Scavenger Routes",
    "Mudlarking Zones",
    "Begging Posts",
    "News Bulletin Spots",
    "Apprentice Hangouts",
    "Runaway Camps"
]
        routine_hb=[
    "School Playgrounds",
    "School Libraries",
    "Dormitory Common Rooms",
    "School Gardens",
    "School Chapels",
    "School Fields",
    "School Rowing Boats",
    "School Shooting Ranges",
    "School Riding Schools",
    "School Tutors’ Offices",
    "Private Parks",
    "Orchards",
    "Stables",
    "Stables’ Saddling Yards",
    "Fish Ponds",
    "Garden Mazes",
    "Greenhouses",
    "Orangeries",
    "Ice Houses",
    "Ruins",
    "Woodland Walks",
    "Cricket Grounds",
    "Horse Racing Tracks",
    "Hunting Fields",
    "Falconry Parks",
    "Shooting Ranges",
    "Bowling Greens",
    "Tennis Courts",
    "Fencing Salons",
    "Swimming Ponds",
    "Boating Lakes",
    "Private Theaters",
    "Music Rooms",
    "Art Galleries",
    "Museums",
    "Lecture Halls",
    "Botanical Gardens",
    "Planetariums",
    "Bookshops",
    "Print Shops",
    "Map Rooms",
    "Assembly Rooms",
    "Pleasure Gardens",
    "Tea Gardens",
    "Carriage Rides",
    "Picnic Spots",
    "Fireworks Viewing Areas",
    "Masquerade Balls",
    "Dancing Academies",
    "Club Rooms",
    "Holiday Retreats"
]
        routine_lg=[
    "Public Washhouses",
    "Shared Courtyards",
    "Communal Kitchens",
    "Spinning Corners",
    "Dyeing Tubs",
    "Bread Ovens",
    "Water Pumps",
    "Water Wells",
    "Sheep Dips",
    "Shared Gardens",
    "Flax Beetles",
    "Market Square Edges",
    "Fish Market Stalls",
    "Vegetable Stalls",
    "Street Vending Corners",
    "Rag Fairs",
    "Pawnbroker Queues",
    "Baker’s Doorsteps",
    "Butcher’s Stalls",
    "Auction House Galleries",
    "Market Gateways",
    "Field Gates",
    "Haystacks",
    "Gleaning Fields",
    "Pasture Edges",
    "Hedgerows",
    "Orchard Grounds",
    "Meadow Banks",
    "Threshing Barn Lofts",
    "Dairy Yards",
    "Potato Pits",
    "temple Porches",
    "temple Yards",
    "Charity School Playgrounds",
    "Almshouse Courtyards",
    "Workhouse Common Rooms",
    "Mission Hall Yards",
    "Sunday School Steps",
    "Benevolent Society Meetings",
    "Nun Convents",
    "Hospital Waiting Areas",
    "Street Corners",
    "Alleyway Ends",
    "Rubble Piles",
    "Mud Flats",
    "Fairground Perimeters",
    "Puppet Show Stages",
    "Street Musician Corners",
    "Fireworks Viewing Areas",
    "Public Bathhouse Yards",
    "Laundry Ponds"
]
        routine_hg=[
    "Dancing Academies",
    "Music Rooms",
    "Drawing Schools",
    "Prician Tutors’ Rooms",
    "Grammar School Playgrounds",
    "Seminary Gardens",
    "Library Reading Rooms",
    "Embroidery Circles",
    "Map Rooms",
    "Science Demonstration Rooms",
    "Private Gardens",
    "Greenhouses",
    "Orangeries",
    "Garden Mazes",
    "Orchards",
    "Fish Ponds",
    "Ice House Entrances",
    "Ruins",
    "Follies",
    "Woodland Walks",
    "Terrace Walks",
    "Pleasure Pavilions",
    "Assembly Rooms",
    "Opera House Boxes",
    "Theater Boxes",
    "Concert Halls",
    "Art Gallery Viewings",
    "Pleasure Gardens",
    "Tea Gardens",
    "Fireworks Viewing Lawns",
    "Masquerade Ball Rooms",
    "Christmas/Seasonal Fairs",
    "temple Naves",
    "templeyards",
    "Charity School Chapels",
    "Benevolent Society Meetings",
    "Mission Hall Yards",
    "Sunday School Classrooms",
    "Almshouse Chapels",
    "Prayer Rooms",
    "Bible Study Groups",
    "Charity Bazaar Stalls",
    "Cricket Grounds",
    "Hunting Fields",
    "Boating Lakes",
    "Swimming Ponds",
    "Bowling Greens",
    "Falconry Parks",
    "Shooting Ranges",
    "Picnic Spots",
    "Carriage Rides",
    "Holiday Retreats"
]

        routines={}
        for h in range(20):
            n=randint(1,18)
            if n==1:
                routines[h]=[randint(20,99),""]  # the hour it happens, the percentage of chance that it happens, what happens
        character_code["Routine"]["Places"]=[]
        def build_routine(pack):
            for i in routines.keys():
                n=pack[randint(0, len(pack)-1)]
                character_code["Routine"]["Places"].append(n)
                routines[i][1]=n

        if networth=="wealth" or networth=="great wealth":
            if age>17:
                if gender==m:
                    build_routine(routine_hm)
                else:
                    build_routine(routine_hw)
            else:
                if gender==m:
                    build_routine(routine_hb)
                else:
                    build_routine(routine_hg)
        else:
            if age>17:
                if gender==m:
                    build_routine(routine_lm)
                else:
                    build_routine(routine_lw)
            else:
                if gender==m:
                    build_routine(routine_lb)
                else:
                    build_routine(routine_lg)

        character_code["Routine"]["Habits"]=[]
        daily_habits=[]
        hf_dh = [
# Morning / waking / toilette
"Wake at dawn and ring for maid",
"Inspect morning weather through window",
"Recite morning prayers",
"Light personal candles or hearth fire",
"Drink warm water or herbal infusion",
"Review daily household schedule",
"Summon lady’s maid",
"Begin morning toilette ritual",
"Brush and arrange hair",
"Wash face with scented water",
"Apply basic skin preparations",
"Select morning dress",
"Fit undergarments and chemise",
"Tighten corset with assistance",
"Adjust petticoats and layers",
"Check mirror appearance critically",
"Apply light powder",
"Add minimal fragrance",
"Choose jewelry for daytime",
"Inspect room cleanliness",
"Open curtains for light",
"Supervise bed making",
"Review correspondence tray",
"Open received letters",
"Dictate replies if needed",
"Read devotional text",
"Practice posture correction",
"Walk short indoor circuit",
"Review household accounts briefly",
"Greet household staff",
"Inspect breakfast preparation",
"Break fast with light meal",
"Drink tea or chocolate beverage",
"Avoid heavy morning exertion",
"Review daily visitor list",
"Check schedule of social calls",
"Confirm carriage availability",
"Examine wardrobe options",
"Adjust ribbons and lace",
"Ensure gloves are prepared",
"Select fan for day use",
"Practice polite speech phrases",
"Read society news",
"Review estate updates",
"Supervise children briefly if present",
"Inspect floral arrangements",
"Adjust room scenting herbs",
"Confirm hair arrangement stability",
"Final mirror inspection",
"Prepare to receive morning visitors",

# grooming / beauty maintenance
"Cleanse hands with perfumed water",
"Apply cold cream preparation",
"Maintain elaborate hairstyle structure",
"Powder wigs or hairpieces",
"Replace hair pins",
"Check complexion treatments",
"Apply lip tint sparingly",
"Maintain nail cleanliness",
"Buff nails lightly",
"Use tooth cleaning powder",
"Rinse mouth with herbal solution",
"Perfume handkerchief",
"Reapply scent to clothing lightly",
"Inspect skin for blemishes",
"Use medicinal balms if needed",
"Adjust headwear or caps",
"Maintain ear jewelry alignment",
"Cleanse eyes with cool water",
"Rest eyes from embroidery strain",
"Rebraid hair if loosened",
"Replace wig curls if flattened",
"Maintain pale complexion regimen",
"Avoid sun exposure intentionally",
"Apply face masks (natural mixtures)",
"Use rosewater compress",
"Maintain neck adornments",
"Adjust corset tightness midday",
"Replace soiled handkerchief",
"Maintain glove cleanliness",
"Inspect embroidery stains on clothing",
"Brush clothing lint",
"Refresh scent sachets",
"Check mirror posture again",
"Correct slouching immediately",
"Maintain slow breathing posture",
"Relax facial expression control",
"Adjust powdered wig symmetry",
"Inspect teeth after meals",
"Reapply powder after exertion",
"Maintain hair curl structure",
"Replace ribbons if frayed",
"Clean jewelry surfaces",
"Polish metal accessories",
"Maintain skin softness routines",
"Apply herbal salves to hands",
"Avoid harsh soaps",
"Maintain beauty journal notes",
"Track complexion changes",
"Adjust grooming schedule seasonally",
"Final grooming check before social contact",

# dressing / wardrobe
"Select undergarments carefully",
"Layer chemise and shifts",
"Fit stays or corset structure",
"Choose gown appropriate to occasion",
"Coordinate color palette",
"Match fabric textures",
"Add lace trimming",
"Attach decorative ribbons",
"Fit stockings",
"Secure garters",
"Choose footwear (slippers or shoes)",
"Adjust shoe fit with ribbons",
"Select outer petticoat",
"Arrange gown drapery",
"Add bodice ornamentation",
"Attach brooch or pins",
"Check sleeve alignment",
"Adjust neckline modestly",
"Fit gloves for daytime",
"Select fan matching outfit",
"Choose parasol if outdoors",
"Apply muff in winter",
"Ensure cloak readiness",
"Fit riding habit if traveling",
"Adjust court dress if required",
"Select jewelry set",
"Avoid over-accessorizing",
"Balance formal vs informal attire",
"Inspect seams for damage",
"Request maid alterations",
"Press fabrics carefully",
"Smooth wrinkles manually",
"Confirm dress train length",
"Practice walking in outfit",
"Adjust posture in corset",
"Ensure mobility within dress",
"Select bonnet or headpiece",
"Secure hat ribbons",
"Match seasonal fabrics",
"Switch wardrobe by time of day",
"Maintain wardrobe inventory",
"Rotate clothing use",
"Store garments properly",
"Protect silks from dust",
"Air garments regularly",
"Mend minor tears",
"Replace worn lace",
"Evaluate fashion from court",
"Plan next outfit ahead",
"Final full attire inspection",

# household supervision
"Inspect kitchen operations",
"Review meal planning",
"Supervise pantry stock",
"Check wine cellar inventory",
"Inspect bread baking",
"Review dairy supply",
"Monitor servant performance",
"Assign daily tasks",
"Review laundry work",
"Inspect linens",
"Approve cleaning schedule",
"Check silverware polishing",
"Review household ledger",
"Authorize expenditures",
"Inspect estate accounts",
"Meet with steward",
"Discuss repairs needed",
"Approve purchases",
"Review garden maintenance",
"Inspect greenhouse",
"Oversee flower cultivation",
"Monitor herbal garden",
"Check carriage maintenance",
"Inspect stables",
"Review horse care",
"Approve feed purchases",
"Supervise child governess",
"Monitor children's education",
"Inspect school lessons",
"Review music practice",
"Oversee embroidery work by servants",
"Check textile storage",
"Inspect furniture condition",
"Approve repairs",
"Manage firewood supply",
"Review heating needs",
"Inspect candle stock",
"Approve soap and oil purchases",
"Supervise household cleanliness",
"Check room arrangements",
"Inspect guest rooms",
"Prepare for visitors",
"Coordinate event hosting",
"Review invitation lists",
"Approve banquet menus",
"Supervise table settings",
"Inspect dining hall setup",
"Oversee etiquette training",
"Review servant dress codes",
"Enforce household discipline",
"Resolve staff disputes",
"Hear petitions from servants",
"Record household expenses",
"Compare supplier prices",
"Evaluate trade quality goods",
"Monitor deliveries",
"Inspect storage rooms",
"Check spice cabinet",
"Supervise baking supplies",
"Review water supply",
"Inspect well condition",
"Monitor household security",
"Lock valuables",
"Manage household keys",
"Review night watch",
"Inspect fire safety",
"Approve repairs schedule",
"Maintain household order",
"Conduct weekly audit",
"Final household inspection",

# social life / court / visits
"Receive morning callers",
"Conduct polite conversation",
"Offer tea to guests",
"Discuss court news",
"Exchange letters of introduction",
"Attend salon gatherings",
"Host small musical evenings",
"Play piano or harpsichord",
"Engage in polite debate",
"Practice court etiquette",
"Attend royal court events",
"Observe court ceremonies",
"Participate in dances",
"Curtsy appropriately",
"Maintain social alliances",
"Visit acquaintances",
"Receive visiting cards",
"Respond to invitations",
"Attend theatrical performances",
"Observe opera evenings",
"Engage in salon philosophy talks",
"Listen to poetry readings",
"Host dinner guests",
"Serve refined meals",
"Maintain conversational decorum",
"Avoid political missteps",
"Exchange gossip cautiously",
"Build patronage relationships",
"Maintain noble connections",
"Attend charity events",
"Donate to causes",
"Sponsor musicians or artists",
"Host intellectual gatherings",
"Practice refined handwriting for letters",
"Send thank-you notes",
"Maintain correspondence etiquette",
"Visit relatives regularly",
"Attend christenings or weddings",
"Observe mourning visits",
"Follow court dress codes",
"Avoid scandal exposure",
"Manage reputation carefully",
"Control emotional expression publicly",
"Maintain reserved demeanor",
"Engage in polite flirtation",
"Avoid improper speech",
"Observe ranking protocols",
"Yield precedence correctly",
"Participate in carriage promenades",
"Be seen in fashionable districts",
"Attend garden parties",
"Engage in light conversation",
"Avoid controversial topics",
"Observe fashion trends",
"Compare dresses socially",
"Display embroidery skills",
"Accept compliments modestly",
"Host musical recitals",
"Invite select guests",
"Control household visibility",
"Attend masquerade events",
"Wear appropriate masks",
"Maintain secrecy at events",
"Participate in seasonal festivals",
"Observe religious holidays socially",
"Attend baptisms",
"Attend funerary ceremonies",
"Offer condolences",
"Maintain alliance networks",
"Exchange gifts",
"Manage dowry discussions",
"Negotiate marriage prospects",
"Attend matchmaking salons",
"Observe court intrigue cautiously",
"Maintain reputation among nobility",
"Avoid public confrontation",
"Control speech in public spaces",
"Maintain elegance in movement",
"Observe seating hierarchies",
"Final social appearance review",

# education / arts / intellectual
"Study literature daily",
"Read classical texts",
"Practice French correspondence",
"Study Latin basics (elite education)",
"Learn Italian or German phrases",
"Practice handwriting scripts",
"Copy passages for penmanship",
"Study history of court",
"Learn mythology references",
"Study moral philosophy",
"Read religious scripture",
"Memorize poetry",
"Practice recitation aloud",
"Learn music theory",
"Practice harpsichord",
"Practice singing scales",
"Study painting techniques",
"Sketch still life objects",
"Learn embroidery patterns",
"Practice lace-making",
"Study dance choreography",
"Practice minuet steps",
"Attend private tutoring",
"Review arithmetic basics",
"Manage household accounting education",
"Learn geography of Europe",
"Study etiquette manuals",
"Read scientific curiosities",
"Observe botanical studies",
"Collect pressed flowers",
"Maintain reading journal",
"Write reflective essays",
"Copy moral maxims",
"Study rhetoric of conversation",
"Practice persuasive speech",
"Learn letter composition",
"Analyze literature aloud",
"Attend salon lectures",
"Discuss philosophy cautiously",
"Practice translation exercises",
"Learn music composition basics",
"Copy musical scores",
"Study fashion illustration",
"Design clothing sketches",
"Learn architectural appreciation",
"Visit art galleries",
"Observe sculpture works",
"Study portrait conventions",
"Practice watercolor painting",
"Maintain sketchbook",
"Study etiquette in writing",
"Analyze court speeches",
"Practice multilingual greetings",
"Memorize noble genealogies",
"Study heraldry symbols",
"Learn arithmetic for budgeting",
"Practice disciplined reading",
"Attend intellectual salons",
"Review books critically",
"Final daily study review",

# leisure / recreation
"Take morning promenade",
"Walk garden paths",
"Observe nature quietly",
"Collect flowers",
"Arrange floral displays",
"Practice embroidery for leisure",
"Play card games socially",
"Play chess or strategy games",
"Listen to chamber music",
"Attend concerts",
"Ride carriage for leisure",
"Visit countryside estates",
"Picnic in gardens",
"Observe seasonal changes",
"Practice light sketching outdoors",
"Read novels privately",
"Enjoy poetry reading",
"Play musical improvisations",
"Host informal tea gatherings",
"Practice dance socially",
"Attend masquerades",
"Watch theatrical comedies",
"Observe horse races",
"Collect decorative objects",
"Rearrange personal cabinets",
"Practice letter-writing for pleasure",
"Exchange coded social notes",
"Listen to gossip discreetly",
"Observe fashion promenades",
"Attend art exhibitions",
"Visit salons informally",
"Enjoy winter fireside reading",
"Drink chocolate or tea socially",
"Practice needlework casually",
"Watch outdoor festivals",
"Attend fireworks displays",
"Participate in music evenings",
"Observe dancing assemblies",
"Engage in intellectual leisure talks",
"Keep diary entries",
"Reflect on social events",
"Collect ribbons or trinkets",
"Practice light gardening",
"Feed ornamental birds",
"Observe fountains",
"Visit libraries",
"Browse illustrated books",
"Practice storytelling",
"Engage in flirtation games",
"Attend seasonal balls",
"Prepare gowns for leisure events",
"Prepare hair for outings",
"Practice walking elegance",
"Observe etiquette in leisure",
"Host private entertainments",
"Play salon riddles",
"Listen to traveling musicians",
"Enjoy countryside air baths",
"Final leisure wind-down",

# health / religion / discipline
"Morning prayer devotion",
"Evening prayer devotion",
"Attend temple services",
"Observe fasting days",
"Read religious meditations",
"Practice moral reflection",
"Maintain gratitude journal",
"Confession preparation",
"Charity almsgiving",
"Visit sick acquaintances",
"Supervise herbal remedies",
"Apply medicinal balms",
"Follow physician instructions",
"Avoid excessive exertion",
"Maintain regulated diet",
"Drink restorative broths",
"Practice controlled breathing",
"Take rest periods",
"Avoid emotional excess",
"Maintain modest conduct",
"Observe mourning etiquette",
"Wear appropriate mourning dress",
"Attend funerals respectfully",
"Pray for deceased",
"Practice self-discipline routines",
"Avoid scandalous environments",
"Maintain moral reputation",
"Review personal conduct",
"Reflect on virtues",
"Practice patience exercises",
"Limit indulgent foods",
"Maintain sleep schedule",
"Retire early at night",
"Avoid late-night socializing",
"Keep room ventilation fresh",
"Maintain cleanliness standards",
"Inspect household hygiene",
"Avoid contagion exposure",
"Use herbal preventive remedies",
"Observe seasonal health practices",
"Maintain emotional composure",
"Practice humility exercises",
"Engage in charitable reflection",
"Support religious institutions",
"Observe holy days strictly",
"Fast or abstain periodically",
"Maintain spiritual reading",
"Avoid idle gossip",
"Practice forgiveness rituals",
"Final nightly reflection",

# correspondence / finance / travel / administration
"Write daily correspondence",
"Seal letters with wax",
"Manage visiting card exchanges",
"Maintain address book",
"Track social obligations",
"Record expenses in ledger",
"Review household budget",
"Approve payments",
"Negotiate dowry arrangements",
"Plan seasonal travel",
"Arrange carriage routes",
"Inspect travel luggage",
"Pack personal items",
"Select travel wardrobe",
"Confirm lodging arrangements",
"Write travel instructions",
"Manage estate correspondence",
"Review contracts",
"Supervise staff hiring decisions",
"Evaluate tutors or governesses",
"Authorize repairs contracts",
"Plan social calendar months ahead",
"Coordinate invitations dispatch",
"Track gift obligations",
"Maintain patronage correspondence",
"Archive important letters",
"Review legal documents",
"Supervise estate income reports",
"Final daily administrative audit",
"Close correspondence tray"
]
        hm_dh = [
# Morning / waking / toilette (60)
"Wake at dawn and ring for valet",
"Inspect weather conditions through window",
"Recite morning prayers",
"Read devotional text briefly",
"Review estate or household reports",
"Receive valet for morning service",
"Wash face and hands with cold water",
"Brush hair or adjust wig",
"Shave or inspect grooming closely",
"Apply minimal scent",
"Select morning undergarments",
"Dress in layered garments with assistance",
"Fasten waistcoat and coat",
"Adjust stockings and breeches",
"Fit shoes or boots",
"Inspect posture in mirror",
"Correct stance and bearing",
"Review correspondence tray",
"Open and scan letters",
"Dictate replies if necessary",
"Read political or financial news",
"Study pamphlets or gazette",
"Review daily appointments",
"Consult steward or secretary",
"Inspect household staff reports",
"Give instructions for the day",
"Check carriage readiness",
"Confirm travel plans",
"Review guest schedule",
"Greet household servants",
"Inspect breakfast preparation",
"Take light morning meal",
"Drink tea, coffee, or chocolate",
"Avoid heavy food early",
"Read philosophical text",
"Practice handwriting briefly",
"Walk indoor halls for exercise",
"Stretch lightly after sleep",
"Review clothing selection",
"Choose appropriate coat and wig",
"Inspect shoes for condition",
"Adjust sword placement if worn",
"Check pocket contents",
"Review financial notes",
"Plan social visits",
"Inspect library briefly",
"Read legal documents",
"Review estate accounts",
"Observe staff performance",
"Confirm daily priorities",
"Check horse readiness",
"Review stable reports",
"Inspect weather for riding",
"Prepare for public appearance",
"Practice controlled expression",
"Finalize grooming and attire",

# grooming / dress / appearance (60)
"Maintain wig styling or hair powdering",
"Clean shave or beard maintenance",
"Apply scent lightly",
"Inspect linen cleanliness",
"Change undergarments daily",
"Select waistcoat matching coat",
"Button coat properly",
"Adjust cravat or neckcloth",
"Polish boots",
"Maintain hat condition",
"Select gloves for outing",
"Check cuff and sleeve alignment",
"Inspect embroidery on garments",
"Repair small tears in clothing",
"Replace worn lace",
"Press clothing with care",
"Maintain walking cane or stick",
"Clean metal accessories",
"Adjust wig curls or powder",
"Inspect complexion care",
"Maintain dental cleanliness",
"Rinse mouth with herbal solution",
"Inspect fingernails",
"Maintain hand cleanliness",
"Apply minimal cosmetic powders if needed",
"Maintain seasonal wardrobe rotation",
"Store garments properly",
"Air clothing regularly",
"Inspect sewing repairs",
"Adjust belt or sash",
"Check sword or ceremonial item fit",
"Select appropriate footwear",
"Maintain uniform or court dress readiness",
"Ensure coat symmetry",
"Maintain hat feather or trim",
"Replace buttons if needed",
"Polish buckles",
"Maintain linen freshness",
"Use fragrance sachets",
"Inspect posture in full attire",
"Practice walking in heavy dress",
"Ensure ease of movement",
"Maintain grooming journal",
"Adjust grooming schedule seasonally",
"Coordinate colors and fabrics",
"Inspect wardrobe inventory",
"Prepare outfits for events",
"Maintain travel clothing readiness",
"Store jewelry or accessories safely",
"Inspect grooming tools",
"Replace worn grooming items",
"Maintain personal hygiene standards",
"Check mirror appearance before leaving",
"Adjust final clothing details",
"Ensure dignified appearance in public",
"Maintain controlled facial expression",
"Final appearance inspection",

# household / estate management (70)
"Inspect estate lands",
"Review tenant obligations",
"Meet steward regularly",
"Audit estate accounts",
"Approve expenditures",
"Review harvest reports",
"Inspect agricultural output",
"Manage rent collection",
"Oversee tax obligations",
"Inspect forestry resources",
"Approve land improvements",
"Review building maintenance",
"Supervise household staff",
"Assign servant duties",
"Evaluate servant performance",
"Resolve staff disputes",
"Inspect kitchen operations",
"Review food supplies",
"Inspect wine cellar",
"Approve provisioning orders",
"Monitor livestock health",
"Inspect stables and horses",
"Review carriage maintenance",
"Inspect hunting grounds",
"Manage game reserves",
"Supervise forestry workers",
"Inspect fencing and boundaries",
"Review construction projects",
"Approve architectural plans",
"Meet with architects or engineers",
"Review financial ledgers",
"Authorize payments",
"Compare supplier contracts",
"Inspect storage facilities",
"Monitor firewood supply",
"Inspect lighting oil and candles",
"Oversee security arrangements",
"Review night watch",
"Inspect armory storage",
"Maintain estate correspondence",
"Review legal disputes",
"Manage tenant complaints",
"Inspect water supply systems",
"Oversee well maintenance",
"Inspect gardens and grounds",
"Supervise greenhouse operations",
"Approve landscaping changes",
"Monitor estate income",
"Plan seasonal agricultural cycle",
"Review trade goods",
"Inspect imported supplies",
"Authorize repairs",
"Check guest accommodations",
"Prepare estate for visitors",
"Coordinate household events",
"Inspect dining arrangements",
"Review servant uniforms",
"Maintain household discipline",
"Conduct weekly audits",
"Inspect cleanliness standards",
"Supervise laundry operations",
"Monitor textile supplies",
"Inspect furniture condition",
"Approve replacements",
"Manage household keys",
"Oversee estate records archive",
"Inspect travel preparations",
"Review estate expansion plans",
"Final estate inspection",

# education / politics / law (70)
"Study classical literature",
"Read Latin and Greek texts",
"Practice rhetoric and speech",
"Study political philosophy",
"Review legal documents",
"Study inheritance law",
"Read history of kingdoms",
"Analyze military strategy texts",
"Study economics of estates",
"Review diplomatic correspondence",
"Practice formal letter writing",
"Memorize classical quotations",
"Study court etiquette manuals",
"Learn foreign languages",
"Practice translation exercises",
"Attend lectures or tutors",
"Study mathematics for finance",
"Review taxation systems",
"Study geography of Europe",
"Analyze trade routes",
"Read scientific works",
"Study natural philosophy",
"Observe experiments or demonstrations",
"Practice debate skills",
"Study constitutional structures",
"Review parliamentary proceedings",
"Follow court politics",
"Analyze alliances and rivalries",
"Maintain political correspondence",
"Study genealogy and lineage",
"Memorize noble relations",
"Study heraldry",
"Read philosophical treatises",
"Practice structured argumentation",
"Attend salons or intellectual gatherings",
"Study religious doctrine",
"Read moral philosophy",
"Practice essay writing",
"Review economic policies",
"Study colonial affairs",
"Analyze trade legislation",
"Study naval or military reports",
"Learn administrative procedures",
"Study estate law",
"Practice diplomatic etiquette",
"Read newspapers critically",
"Maintain research notes",
"Study engineering basics",
"Observe scientific instruments",
"Practice logical reasoning",
"Study classical art theory",
"Review architecture principles",
"Study cultural history",
"Attend academic lectures",
"Discuss philosophy in salons",
"Practice multilingual communication",
"Analyze historical case studies",
"Study governance models",
"Review court speeches",
"Prepare political arguments",
"Maintain intellectual journal",
"Study finance management theory",
"Review treaties and alliances",
"Study legal precedent",
"Analyze taxation reforms",
"Final intellectual review",

# military / hunting / dueling (70)
"Train in fencing practice",
"Practice pistol shooting",
"Maintain personal arms",
"Inspect sword condition",
"Attend military drills if required",
"Study battlefield tactics",
"Practice riding at speed",
"Train endurance on horseback",
"Inspect hunting dogs",
"Prepare hunting equipment",
"Organize hunting parties",
"Ride to hunting grounds",
"Track game in forest",
"Participate in stag hunting",
"Participate in fox hunting",
"Observe hunting etiquette",
"Maintain hunting attire",
"Clean firearms",
"Load pistols safely",
"Practice marksmanship",
"Study dueling etiquette",
"Prepare for duels if challenged",
"Maintain honor code awareness",
"Inspect saddle and tack",
"Train horses for combat readiness",
"Practice formation riding",
"Review militia obligations",
"Attend officer gatherings",
"Study military history",
"Review strategy manuals",
"Maintain readiness for service",
"Inspect carriage for travel defense",
"Practice sword drills",
"Maintain physical conditioning",
"Engage in sparring",
"Observe battlefield reenactments",
"Maintain hunting lodge readiness",
"Inspect terrain maps",
"Plan hunting expeditions",
"Coordinate hunting staff",
"Maintain dogs and falcons",
"Clean riding boots",
"Prepare hunting weapons",
"Inspect ammunition supply",
"Practice quick draw",
"Train reflex control",
"Review dueling pistols",
"Maintain etiquette under challenge",
"Study aristocratic honor codes",
"Practice controlled aggression",
"Observe military ceremonies",
"Attend officer social clubs",
"Maintain riding discipline",
"Inspect horse tack regularly",
"Train in cold weather endurance",
"Practice navigation outdoors",
"Review military correspondence",
"Maintain readiness posture",
"Inspect hunting grounds safety",
"Organize seasonal hunts",
"Study combat history",
"Final readiness inspection",

# social / club / court life (70)
"Attend court receptions",
"Engage in formal introductions",
"Participate in salons",
"Attend gentlemen’s clubs",
"Engage in political discussions",
"Host dinner parties",
"Receive guests formally",
"Attend opera performances",
"Attend theatre premieres",
"Participate in balls",
"Engage in polite conversation",
"Maintain patronage networks",
"Exchange visiting cards",
"Manage reputation carefully",
"Engage in diplomatic socializing",
"Observe etiquette strictly",
"Maintain alliances",
"Attend royal ceremonies",
"Participate in seasonal festivals",
"Engage in gambling salons cautiously",
"Attend intellectual gatherings",
"Listen to musical performances",
"Participate in debates",
"Exchange news and gossip",
"Host private soirées",
"Attend art exhibitions",
"Visit aristocratic estates",
"Make formal social calls",
"Maintain court presence",
"Observe rank hierarchy",
"Engage in matchmaking discussions",
"Attend wedding ceremonies",
"Attend funerals respectfully",
"Offer condolences appropriately",
"Exchange gifts strategically",
"Maintain romantic discretion",
"Observe fashion at court",
"Attend promenades",
"Be seen in public gardens",
"Participate in carriage rides socially",
"Attend masquerades",
"Maintain secrecy at social events",
"Host musical evenings",
"Engage in literary discussions",
"Support artists or musicians",
"Maintain intellectual image",
"Attend philosophical salons",
"Observe political currents",
"Manage social rivalries",
"Maintain polite demeanor",
"Engage in controlled flirtation",
"Avoid scandal exposure",
"Maintain decorum at all times",
"Observe seating precedence",
"Yield rank appropriately",
"Participate in hunting parties socially",
"Attend club dinners",
"Engage in card games",
"Observe etiquette of gambling",
"Maintain composure under scrutiny",
"Attend charity functions",
"Support patronage requests",
"Maintain noble visibility",
"Final social conduct review",

# leisure (50)
"Read novels privately",
"Write personal diary",
"Play chess or cards",
"Walk gardens for leisure",
"Ride horseback for pleasure",
"Listen to chamber music",
"Practice musical instrument",
"Attend concerts",
"Sketch landscapes",
"Collect curiosities",
"Visit art collections",
"Engage in philosophical reading",
"Take countryside rides",
"Host informal gatherings",
"Practice letter writing for pleasure",
"Observe nature",
"Go fishing as leisure",
"Attend festivals",
"Watch theatre performances",
"Enjoy poetry reading",
"Relax in gardens",
"Visit libraries",
"Collect books",
"Study art for enjoyment",
"Practice fencing as sport",
"Play billiards or table games",
"Attend masquerades",
"Engage in storytelling",
"Enjoy fireside reading",
"Observe architecture tours",
"Visit country estates",
"Take baths for relaxation",
"Practice gardening",
"Feed animals",
"Engage in light hunting",
"Attend musical improvisations",
"Enjoy wine tasting socially (non-excessive)",
"Observe public spectacles",
"Spend time in salons informally",
"Engage in light debate",
"Practice drawing portraits",
"Collect artworks",
"Listen to traveling musicians",
"Enjoy carriage rides",
"Observe street life discreetly",
"Engage in quiet reflection",
"Attend garden parties",
"Watch fireworks displays",
"Final leisure wind-down",

# health / religion / discipline (40)
"Morning prayer",
"Evening prayer",
"Attend temple services",
"Observe fasting days",
"Maintain physical exercise",
"Follow physician advice",
"Regulate diet",
"Avoid excess alcohol",
"Take restorative walks",
"Maintain sleep discipline",
"Practice breathing exercises",
"Maintain hygiene standards",
"Use medicinal remedies when needed",
"Avoid overexertion",
"Practice moderation in all habits",
"Maintain moral reflection",
"Attend confession or spiritual counsel",
"Engage in charitable acts",
"Support religious institutions",
"Observe holy days",
"Maintain emotional control",
"Avoid scandalous behavior",
"Practice humility",
"Reflect on conduct daily",
"Maintain gratitude practice",
"Care for mental composure",
"Limit indulgence",
"Maintain seasonal health routines",
"Avoid contagious environments",
"Use herbal treatments",
"Maintain orderly living space",
"Practice patience",
"Observe mourning etiquette",
"Maintain modest conduct",
"Support family obligations",
"Engage in spiritual reading",
"Avoid idle gossip",
"Practice forgiveness",
"Maintain disciplined routine",
"Final nightly reflection",

# correspondence / finance / travel / admin (50)
"Write daily correspondence",
"Seal letters with wax",
"Manage estate communications",
"Review financial accounts",
"Approve expenditures",
"Track investments",
"Maintain correspondence archives",
"Plan travel itineraries",
"Arrange carriage transport",
"Inspect luggage",
"Pack travel necessities",
"Select travel wardrobe",
"Confirm lodging arrangements",
"Coordinate servants for travel",
"Review contracts",
"Negotiate agreements",
"Manage legal documentation",
"Oversee estate revenues",
"Review tax obligations",
"Maintain diplomatic correspondence",
"Organize social calendar",
"Dispatch invitations",
"Track gift obligations",
"Maintain address records",
"Supervise staff hiring",
"Evaluate tutors or staff",
"Authorize repairs contracts",
"Inspect estate correspondence",
"Review business dealings",
"Maintain account ledgers",
"Approve payments",
"Plan seasonal migration between residences",
"Coordinate estate managers",
"Review shipping or trade documents",
"Maintain financial planning",
"Archive important documents",
"Inspect administrative systems",
"Manage estate security reports",
"Review political correspondence",
"Plan future obligations",
"Organize documentation filing",
"Monitor estate profitability",
"Coordinate correspondence networks",
"Prepare for official visits",
"Supervise administrative staff",
"Final administrative audit",
"Close correspondence desk"
]
        lm_dh = [

# MORNING PERSONAL ROUTINES (1–80)

"Wake before sunrise",
"Check immediate surroundings for safety",
"Sit up and orient to environment",
"Stretch stiff muscles after sleep",
"Inspect sleeping area for pests",
"Fold or straighten bedding",
"Shake out clothing worn overnight",
"Check weather by stepping outside or window",
"Wash face with available water",
"Rinse hands and forearms",
"Comb or adjust hair if present",
"Check skin for wounds or irritation",
"Apply basic ointment if available",
"Relieve bodily needs in designated area",
"Clean hands afterward",
"Put on daily underlayers",
"Tighten or adjust worn garments",
"Check footwear condition",
"Repair shoes or wrap feet if needed",
"Gather personal belongings",
"Check tools or work implements",
"Prepare work sack or basket",
"Eat small breakfast if available",
"Drink water or weak broth",
"Store leftover food securely",
"Check money or valuables hidden on body",
"Count coins or wages if any",
"Plan where to seek work",
"Decide primary survival task for day",
"Leave sleeping area",
"Lock or secure shared space if possible",
"Walk to labor site",
"Observe streets while walking",
"Avoid authority patrols if needed",
"Look for job boards or hiring spots",
"Join queue of laborers",
"Stand in designated waiting area",
"Exchange brief greetings with peers",
"Observe foreman or employer arrival",
"Prepare to present oneself for hire",
"Carry personal tools visibly",
"Stay alert for selection calls",
"Move closer when opportunity appears",
"Respond quickly to hiring request",
"Confirm wage or task verbally",
"Accept assigned labor role",
"Follow employer to worksite",
"Adjust clothing for work conditions",
"Secure belongings before work begins",
"Drink water before exertion",
"Mentally prepare for physical labor",
"Check for injuries before starting",
"Set personal pace expectation",
"Position oneself at assigned station",
"Listen to instructions carefully",
"Repeat instructions internally for memory",
"Observe experienced workers",
"Prepare hands for rough work",
"Warm up muscles briefly",
"Confirm understanding of task",
"Begin work promptly",
"Maintain awareness of supervisor",
"Avoid unnecessary conversation",
"Focus on endurance management",
"Track time mentally during labor",
"Adjust effort to avoid exhaustion",
"Pause briefly when permitted",
"Drink water during allowed breaks",
"Eat small ration during midday break",
"Inspect hands for cuts during break",
"Rest in shade or corner briefly",
"Return to work promptly after break",
"Check remaining stamina",
"Continue repetitive labor",
"Maintain tool grip carefully",
"Observe safety of surroundings",
"Avoid conflict with coworkers",
"End work when dismissed",
"Collect wages or tokens immediately",
"Check payment accuracy",
"Secure earnings on body",
"Return tools if required",

# AFTERNOON / WORK CONTINUATION ROUTINES (81–160)

"Walk to secondary job site if applicable",
"Search for additional work opportunities",
"Deliver messages or goods for pay",
"Carry loads across town",
"Assist merchants or craftsmen",
"Stand ready for casual hiring again",
"Wait at dock or market for work",
"Help unload arriving goods",
"Sort materials as instructed",
"Stack cargo carefully",
"Clean work area after task",
"Return borrowed tools",
"Check body for injuries again",
"Wrap wounds with cloth if needed",
"Continue labor if energy remains",
"Rest briefly between tasks",
"Share information about job openings",
"Negotiate small side jobs",
"Perform quick errands for coins",
"Buy cheapest available food",
"Eat second small meal",
"Drink water from public source",
"Refill container if possible",
"Walk to next obligation",
"Visit workshop for apprenticeship duties",
"Perform assigned repetitive task",
"Observe master or overseer closely",
"Repeat learned technique",
"Correct mistakes immediately",
"Ask minimal necessary questions",
"Continue steady production pace",
"Clean tools after use",
"Organize workspace briefly",
"Receive correction or punishment if given",
"End apprenticeship duties",
"Walk home or lodging area",
"Observe street conditions for danger",
"Avoid theft or harassment",
"Check if family needs assistance",
"Collect firewood or water en route",
"Deliver earned goods or messages home",
"Assist household member briefly",
"Share food with family",
"Report earnings to household head",
"Store earnings securely",
"Hide money or valuables",
"Repair clothing tears from day",
"Wash hands and face again",
"Remove work grime if possible",
"Sit briefly to recover",
"Stretch tired limbs",
"Check feet for damage",
"Wrap feet or change socks",
"Prepare simple evening meal",
"Eat with household or alone",
"Clean eating area",
"Dispose of waste",
"Fetch water for evening use",
"Assist siblings or dependents",
"Help elder family member",
"Listen to household news",
"Discuss next day labor plans",
"Plan early wake-up time",
"Prepare tools for next day",
"Set aside clothing for reuse",
"Dry damp garments",
"Inspect bedding condition",
"Reorganize sleeping space",
"Protect possessions from theft",
"Set simple security measures",
"Mentally review day's earnings",
"Reflect on survival needs",
"Prepare for night rest",

# EVENING / COMMUNITY / SURVIVAL ROUTINES (161–240)

"Attend local tavern or gathering briefly",
"Exchange news of work opportunities",
"Listen to street rumors",
"Avoid conflicts in public spaces",
"Maintain low-profile behavior",
"Sit with peers for short rest",
"Discuss wages and employers",
"Trade minor goods informally",
"Play simple games for distraction",
"Observe authority presence in streets",
"Return home before curfew",
"Check family members are present",
"Secure lodging entrance",
"Share remaining food if any",
"Light candle or fire if possible",
"Perform basic washing before sleep",
"Clean hands and face again",
"Remove work clothing",
"Inspect clothing for repair needs",
"Patch garments if possible",
"Prepare tools for next day",
"Place valuables in hidden spot",
"Check for pests in sleeping area",
"Arrange bedding",
"Lie down to rest briefly",
"Listen for disturbances outside",
"Mentally rehearse next day plan",
"Reflect on survival priorities",
"Suppress anxiety through routine",
"Observe noise outside settlement",
"Respond to family needs if called",
"Drink final water before sleep",
"Check bodily pain or injuries",
"Apply simple salves if available",
"Cover body for warmth",
"Adjust sleeping position for comfort",
"Share sleeping space with others",
"Ensure children are settled",
"Confirm family safety",
"Rest eyes briefly",
"Listen to nighttime environment",
"Stay alert to danger",
"Gradually reduce awareness for sleep",
"Fall asleep when exhaustion allows",
"Wake briefly during night disturbances",
"Reposition bedding if discomfort occurs",
"Check valuables again if necessary",
"Return to sleep",
"Repeat cycle of partial waking",
"Monitor temperature changes",
"Adjust covering layers",
"Endure noise or crowding",
"Maintain sleep despite hardship",
"Wake early if required for labor",

# PERSONAL HYGIENE / SELF-MAINTENANCE (241–300)

"Wash hands whenever water is available",
"Clean face daily if possible",
"Clean teeth with cloth or stick",
"Trim or maintain nails if tools exist",
"Check skin for infection",
"Treat minor wounds",
"Avoid spreading dirt to food",
"Shake out clothing daily",
"Air clothing when possible",
"Remove lice or pests manually",
"Wash body partially when possible",
"Use shared bathing spaces if available",
"Dry body thoroughly",
"Rotate clothing use",
"Repair garments regularly",
"Reinforce seams by hand",
"Clean footwear or wrappings",
"Replace worn bindings",
"Maintain minimal scent masking",
"Avoid waste accumulation around sleeping area",
"Dispose of bodily waste properly",
"Clean utensils after use",
"Store food away from pests",
"Check for mold or spoilage",
"Maintain water cleanliness",
"Filter or settle water if possible",
"Boil water if access exists",
"Avoid contaminated sources",
"Maintain basic grooming when time allows",
"Cut hair if necessary for hygiene",
"Prevent infestation spread",
"Clean shared sleeping space",
"Maintain personal cleanliness discipline",
"End hygiene cycle",

# FAMILY / SOCIAL / ECONOMIC SURVIVAL (301–360)

"Check family members’ condition daily",
"Share income with household",
"Receive instructions from elder",
"Assist children with basic needs",
"Care for sick relatives",
"Collect communal water",
"Share food distribution decisions",
"Attend local religious observance",
"Participate in community tasks",
"Exchange favors with neighbors",
"Maintain informal labor networks",
"Borrow tools when needed",
"Repay small debts when possible",
"Negotiate survival arrangements",
"Listen to job information from peers",
"Protect family reputation in community",
"Avoid disputes with neighbors",
"Resolve minor conflicts verbally",
"Support household emotional stability",
"Maintain household chores division",
"Gather firewood or fuel daily",
"Assist in cooking preparation",
"Help repair shelter",
"Maintain roof or walls if needed",
"Organize shared sleeping arrangements",
"Discuss migration or work plans",
"Plan seasonal labor movement",
"Check market prices informally",
"Adapt consumption to income",
"Reduce unnecessary spending",
"Maintain survival discipline",

# PERSONAL DISCIPLINE / MENTAL ROUTINES (361–420)

"Wake at consistent early hour",
"Repeat daily mental survival plan",
"Mentally track earnings",
"Review physical condition",
"Set priority tasks for survival",
"Maintain alertness to opportunity",
"Practice endurance mindset",
"Control emotional reactions",
"Suppress conflict impulses",
"Observe environment constantly",
"Stay aware of authority risk",
"Practice patience during waiting",
"Accept uncertainty of work",
"Rehearse responses to employers",
"Mentally review skills learned",
"Plan small skill improvements",
"Recall instructions from masters",
"Evaluate mistakes from previous day",
"Commit to repetitive improvement",
"Maintain focus during monotonous labor",
"Reinforce habit of early rising",
"Maintain awareness of food supply",
"Track exhaustion levels",
"Limit unnecessary movement",
"Conserve energy throughout day",
"Maintain vigilance in crowds",
"Avoid risky shortcuts",
"Observe patterns of opportunity",
"Develop familiarity with routes",
"Strengthen routine consistency",
"End mental discipline cycle",

# NIGHT ROUTINES (421–500)

"Secure sleeping area each night",
"Check surroundings for threats",
"Confirm family is present",
"Store valuables securely",
"Arrange bedding carefully",
"Remove dirty clothing",
"Clean feet before sleep",
"Wash face if water exists",
"Inspect body for injuries",
"Apply basic treatment if needed",
"Share final food portion",
"Drink final water",
"Sit quietly before sleep",
"Reflect on survival outcome of day",
"Plan immediate next day work",
"Set mental alarm for early wake",
"Listen to nighttime sounds",
"Maintain quiet alertness",
"Respond to disturbances if needed",
"Adjust sleeping position",
"Cover body against cold",
"Share warmth with others",
"Check pests or insects",
"Re-secure belongings if moved",
"Ensure tools are ready for morning",
"Mentally rehearse walking route",
"Confirm planned work location",
"Recall wage expectations",
"Release tension from body",
"Slow breathing deliberately",
"Allow fatigue to dominate",
"Fall asleep gradually",
"Wake intermittently if necessary",
"Re-check environment briefly",
"Return to sleep",
"Maintain partial awareness of danger",
"Repeat sleep cycles",
"Endure discomfort without complaint",
"Adjust bedding layers as needed",
"Listen for external threats",
"Monitor household safety indirectly",
"Remain mentally prepared to flee",
"Stay in shared sleeping formation",
"Minimize movement to avoid disturbance",
"Maintain silence throughout night",
"Wake before sunrise naturally",
"Check first light conditions",
"Prepare to begin next labor cycle",
"End daily survival loop"
]
        lf_dh = [

# MORNING SURVIVAL / START OF DAY (1–80)

"Wake before sunrise in shared sleeping space",
"Check immediate surroundings for safety",
"Quietly assess family members’ condition",
"Adjust bedding or straw mat",
"Shake out clothing worn overnight",
"Inspect body for injuries or illness",
"Wash face with available water",
"Rinse hands carefully",
"Relieve bodily needs in designated area",
"Clean hands afterward",
"Comb or finger-comb hair if tools unavailable",
"Check clothing for tears",
"Mend clothing quickly if needed",
"Put on reused daily garments",
"Tie hair back for work",
"Check footwear or foot wrappings",
"Repair shoes or bindings if possible",
"Gather personal belongings",
"Secure small valuables on body",
"Check children’s condition if present",
"Wake children or dependents if needed",
"Feed infants or younger siblings if applicable",
"Prepare simple breakfast if food exists",
"Share food among household members",
"Drink water or weak broth",
"Store remaining food safely",
"Collect water from well or fountain",
"Carry water back to household",
"Prepare fire or stove if available",
"Collect fuel (wood, coal, dung)",
"Light cooking fire carefully",
"Prepare work tools (needle, basket, etc.)",
"Check materials for day's labor",
"Pack items for street or field work",
"Confirm work obligation or employer demand",
"Prepare for domestic service duties",
"Prepare for market selling if applicable",
"Prepare for laundry or cleaning work",
"Prepare for textile or workshop labor",
"Leave home early on foot",
"Carry children if necessary",
"Lock or secure living space if possible",
"Check weather conditions",
"Dress for exposure (cold/heat)",
"Avoid authority or unsafe areas while leaving",
"Walk to employer’s house or worksite",
"Join other workers en route",
"Observe hiring spots if casual labor",
"Wait at market or household gate for instruction",
"Stand ready for assignment",
"Carry work tools visibly",
"Mentally prepare for long labor day",
"Observe employer or overseer arrival",
"Respond promptly to instructions",
"Confirm wages or task expectations if possible",
"Follow assigned direction",
"Begin movement toward work area",
"Adjust posture for endurance work",
"Observe surrounding risks or threats",
"Avoid conflict with others",
"Maintain low profile in public spaces",
"Drink water before work begins",
"Check physical stamina",
"Stabilize emotional state for work",
"Focus attention on immediate tasks",
"Begin labor without delay",
"Follow established routine from employer",
"Stay close to assigned group",
"Observe skilled workers for guidance",
"Minimize unnecessary speech",
"Maintain steady pace of work",
"Prepare mentally for repetition",
"Check body for pain periodically",
"Continue work despite discomfort",
"Wait for break signals",

# WORK / LABOR ROUTINES (81–180)

"Perform domestic cleaning duties",
"Sweep and scrub floors",
"Wash clothing by hand",
"Carry water for household use",
"Prepare food ingredients",
"Cook simple meals under instruction",
"Clean cooking utensils",
"Fetch groceries or supplies",
"Assist employer’s children care",
"Rock or soothe infants",
"Wash linens and hang to dry",
"Iron clothing with heated tools",
"Mend garments with needle and thread",
"Spin thread or weave textiles",
"Sort raw fabric materials",
"Dye cloth using natural substances",
"Clean rooms and furniture",
"Polish household items",
"Empty waste containers",
"Carry chamber pots for disposal",
"Assist in tavern or inn service",
"Serve food and drinks",
"Clean tables after use",
"Wash dishes and cups",
"Prepare beds for guests",
"Assist in bakery work",
"Knead dough if required",
"Clean bakery surfaces",
"Carry baked goods for delivery",
"Assist in market stall selling",
"Arrange goods for display",
"Call out goods for sale",
"Handle small transactions",
"Return unsold goods",
"Assist in agricultural field work",
"Weed crops or harvest produce",
"Carry baskets of harvest",
"Assist livestock feeding",
"Clean animal areas",
"Assist in laundry services for others",
"Deliver washed clothes",
"Collect and sort garments",
"Assist in textile workshops",
"Sew repetitive seams",
"Cut fabric pieces",
"Assist rope making or candle making",
"Package finished goods",
"Carry goods between locations",
"Deliver messages for employer",
"Run errands across town",
"Assist in medical or apothecary tasks",
"Clean instruments or containers",
"Prepare herbs or remedies",
"Assist in brewing or food production",
"Clean production spaces",
"Carry heavy loads when required",
"Help construction labor informally",
"Carry bricks or water",
"Clear debris or rubble",
"Sweep streets or public areas",
"Collect waste or refuse",
"Assist in dock or port work",
"Carry cargo to ships",
"Sort small shipments",
"Assist in inns during peak hours",
"Clean guest rooms repeatedly",
"Attend to employer's personal needs",
"Fetch clothing or accessories",
"Prepare baths for employer",
"Assist dressing of employer",
"Carry messages within household",
"Wait for further instruction",
"Stand by during idle periods",
"Observe senior workers",
"Repeat assigned tasks continuously",
"Endure long working hours",

# AFTERNOON ROUTINES / CONTINUATION (181–260)

"Continue labor without interruption",
"Respond to employer commands immediately",
"Carry heavier loads as needed",
"Assist multiple simultaneous tasks",
"Adjust pace due to fatigue",
"Rest briefly when permitted",
"Drink water when available",
"Eat small midday ration",
"Share food if necessary",
"Check children or dependents if nearby",
"Continue sewing or manual craft",
"Stand for long hours in service",
"Clean up after meals or work sessions",
"Prepare second round of cleaning",
"Assist in laundry drying and folding",
"Deliver items across neighborhoods",
"Navigate crowded streets carefully",
"Avoid harassment or theft",
"Wait for additional tasks",
"Observe employer mood or demands",
"Anticipate new instructions",
"Repeat repetitive craft motions",
"Repair damaged goods quickly",
"Assist in food preparation cycles",
"Rest hands briefly from strain",
"Continue textile or needlework",
"Sort materials repeatedly",
"Maintain silence during supervision",
"Clean spills or mess immediately",
"Prepare evening meal components",
"Carry water again if needed",
"Assist in market closing duties",
"Pack unsold goods",
"Return borrowed tools",
"Deliver earnings to household head",
"Walk back to lodging or home",
"Collect children from care area if needed",
"Carry infants or goods home",
"Assist family members immediately",
"Prepare fire for evening cooking",
"Wash hands and arms",
"Clean work stains from clothing if possible",
"Repair clothing damage from work",
"Check household food supply",
"Share remaining food",
"Prepare simple dinner",
"Feed children and dependents",
"Clean eating area",
"Dispose of waste",
"Fetch additional water if required",
"Assist elderly family members",
"Discuss next day work arrangements",
"Store tools for next day",
"Dry clothing for reuse",
"Organize sleeping area",
"Set aside garments for repair",
"Mentally note earnings or obligations",
"Check debt or payment expectations",
"Prepare for next day labor search",
"Secure small valuables",
"Protect belongings from theft",
"Rest briefly before evening tasks",

# EVENING / COMMUNITY / SOCIAL SURVIVAL (261–340)

"Attend communal gathering or street interaction",
"Exchange information about work opportunities",
"Share news of employers or wages",
"Listen to rumors of danger or opportunity",
"Avoid conflict in public spaces",
"Maintain cautious behavior in crowds",
"Return home before curfew",
"Check safety of household entrance",
"Secure door or living space",
"Sit briefly to rest",
"Talk with family members",
"Share emotional support within household",
"Assist neighbors informally",
"Exchange favors or small goods",
"Participate in informal childcare sharing",
"Help other women with chores",
"Attend religious gathering if possible",
"Pray or reflect briefly",
"Observe community rules or customs",
"Avoid attracting authority attention",
"Stay close to safe routes",
"Carry small items discreetly",
"Listen for employer summons",
"Prepare for possible night work",
"Continue light domestic tasks",
"Repair clothing by candlelight",
"Spin or sew during idle time",
"Prepare items for next day sale",
"Check sleeping space for pests",
"Arrange bedding for family",
"Ensure children are settled",
"Share final meal portion",
"Drink final water of day",
"Wash face and hands again",
"Remove work garments",
"Inspect body for injuries",
"Apply basic home remedies",
"Cover wounds or sores",
"Discuss survival plans quietly",
"Set alarm for early wake",
"Reflect on earnings and needs",
"Mentally review day’s failures",
"Mentally prepare coping strategies",
"Reduce noise in household",
"Dim or extinguish light source",
"Sit quietly before sleep",
"Listen for external disturbances",
"Stay alert to danger",
"Check valuables again",
"Reorganize sleeping arrangement",
"Ensure family proximity during sleep",
"Prepare for night interruptions",
"Lie down carefully",
"Rest exhausted body",
"Fall asleep when possible",

# PERSONAL HYGIENE / MAINTENANCE (341–400)

"Wash hands whenever water is available",
"Clean face daily if possible",
"Wipe body with cloth when bathing unavailable",
"Detangle or restrain hair",
"Remove lice or pests manually",
"Shake out clothing daily",
"Air garments when possible",
"Patch clothing repeatedly",
"Wash undergarments when possible",
"Clean feet after work",
"Wrap feet if shoes unavailable",
"Inspect skin for infection",
"Treat small wounds",
"Avoid contamination of food",
"Clean shared utensils",
"Dispose of waste carefully",
"Maintain sleeping cleanliness",
"Change clothing when possible",
"Reuse garments efficiently",
"Dry clothing near fire",
"Boil water if fuel available",
"Filter water through cloth if needed",
"Avoid polluted water sources",
"Clean work tools after use",
"Sharpen or maintain tools",
"Prevent infestation in bedding",
"Maintain minimal grooming appearance",
"Cut or tie hair for practicality",
"Avoid strong scents or dirt buildup",
"Clean hands before eating",
"Maintain basic oral hygiene with cloth",
"Prevent spread of illness within household",
"Avoid contact with sick individuals when possible",
"Maintain menstrual hygiene if applicable",
"Wash cloths discreetly",
"Dry hygiene cloths hidden",
"Protect against cold exposure",
"Avoid overheating during labor",
"Maintain skin dryness when possible",
"End hygiene maintenance cycle",

# FAMILY / ECONOMIC SURVIVAL (401–460)

"Check children’s condition daily",
"Feed infants or younger siblings",
"Share food among household members",
"Care for sick relatives",
"Assist elderly family members",
"Coordinate household chores with others",
"Collect water for household use",
"Gather firewood or fuel",
"Prepare shared meals",
"Maintain household cleanliness",
"Support family income generation",
"Deliver earnings to household authority",
"Discuss survival needs with family",
"Plan next day labor participation",
"Assist partner or relatives in work",
"Help neighbors in exchange system",
"Borrow essential items when needed",
"Repay small debts when possible",
"Exchange favors for survival",
"Participate in informal labor networks",
"Attend local market for supplies",
"Sell small goods if possible",
"Care for household animals",
"Repair shelter or living space",
"Maintain sleeping area together",
"Share childcare responsibilities",
"Protect children from hazards",
"Maintain household emotional stability",
"Support collective decision-making",
"Adapt consumption to scarcity",
"Reduce food usage when needed",
"Coordinate survival strategies",
"Observe community assistance systems",
"Maintain relationships with employers",
"Protect family reputation",
"Avoid conflict with neighbors",
"Seek help from kin networks",
"Maintain informal safety alliances",
"Monitor market prices",
"Adjust work choices accordingly",
"End family survival coordination",

# NIGHT / FINAL ROUTINES (461–500)

"Secure sleeping area for night",
"Check surroundings for threats",
"Ensure family is present and safe",
"Arrange bedding for group sleep",
"Remove remaining work clothing",
"Clean hands and face before sleep",
"Inspect body for injuries",
"Apply simple remedies if needed",
"Share final food portion",
"Drink remaining water",
"Sit quietly to reduce stress",
"Listen to nighttime environment",
"Mentally review survival of day",
"Plan immediate next day work",
"Set intention to wake early",
"Check valuables hidden in bedding",
"Re-secure belongings",
"Ensure tools are ready for morning",
"Cover body with available cloth",
"Adjust sleeping position for comfort",
"Share warmth with others",
"Respond to nighttime disturbances if needed",
"Re-check children or dependents",
"Return to rest",
"Maintain light awareness during sleep",
"Wake briefly if noise occurs",
"Reassess safety quickly",
"Return to sleep cycle",
"Endure discomfort of space and crowding",
"Adjust bedding during night if necessary",
"Remain silent throughout night",
"Maintain readiness to move if danger arises",
"Wake before dawn naturally or by habit",
"Check first light conditions",
"Prepare mentally for next labor cycle",
"Stretch stiff muscles before rising",
"End daily survival loop"
]

        def build_habits(pack):
            x=randint(1,5)
            for i in range(x):
                n=pack[randint(0,len(pack)-1)]
                character_code["Routine"]["Habits"].append(n)
                daily_habits.append(n)

        if networth=="wealth" or networth=="great wealth":
            if gender==m:
                build_habits(hm_dh)
            else:
                build_habits(hf_dh)
        else:
            if gender==m:
                build_habits(lm_dh)
            else:
                build_habits(lf_dh)


       # Fears
       
        all_fears = [
    'smallpox',
    'the plague returning',
    'feverish illness',
    'consumption',
    'cholera',
    'typhus',
    'dysentery',
    'malaria',
    'scarlet fever',
    'measles',
    'whooping cough',
    'croup',
    'rabies',
    'tetanus',
    'gangrene',
    'infected cuts',
    'broken bones healing badly',
    'lost teeth',
    'toothache',
    'blindness',
    'deafness',
    'lameness',
    'deformity',
    'madness',
    'epileptic fits',
    'stroke',
    'apoplexy',
    'childbed fever',
    'miscarriage',
    'stillbirth',
    'infant death',
    'scurvy',
    'rickets',
    'worms',
    'lice',
    'fleas',
    'bedbugs',
    'lice in clothing',
    'pestilential air',
    'quack remedies',
    'poisoned medicine',
    'bad surgeons',
    'unsterilized instruments',
    'bloodletting gone wrong',
    'cautery burns',
    'amputation',
    'surgical infection',
    'feigned illness not believed',
    'chronic pain',
    'old age weakness',
    'bad harvest',
    'crop failure',
    'grain shortages',
    'rising bread prices',
    'empty larders',
    'famine',
    'starvation',
    'debt',
    'rent arrears',
    'landlord eviction',
    'losing a tenancy',
    'workhouse confinement',
    'charity rejection',
    'begging in the street',
    'selling household goods',
    'pawned possessions',
    'counterfeit coins',
    'low wages',
    'unpaid wages',
    'joblessness in winter',
    'failed market sales',
    'theft of coins',
    'lost livestock',
    'dead draught animals',
    'expensive feed',
    'tax collectors',
    'tithes due',
    'poor relief denial',
    'food adulteration',
    'spoiled grain',
    'stale flour',
    'bad beer',
    'expensive salt',
    'short firewood',
    'lack of candles',
    'bare cupboards',
    'winter hunger',
    'crushed trade',
    'bad prices for wool',
    'bad prices for crops',
    'loss of savings',
    'bankruptcy',
    'confiscation of goods',
    'usury',
    'owing a merchant',
    'being unable to pay a dowry',
    'no money for medicine',
    'no money for burial',
    'facing the parish poor box',
    'poverty becoming visible',
    'foreign invasion',
    'conscription',
    'press gangs',
    'soldiers quartered at home',
    'looting troops',
    'battle nearby',
    'cannon fire',
    'musket fire',
    'raids on villages',
    'burned farms',
    'burned barns',
    'plundered templees',
    'naval blockade',
    'ship seizure',
    'privateers',
    'pirates',
    'civilians caught in crossfire',
    'losing a son to war',
    'losing a husband to war',
    'losing a brother to war',
    'captivity',
    'prisoner exchange',
    'being accused of treason',
    'public executions after revolt',
    'rebellion in the countryside',
    'urban riots',
    'food riots',
    'bread riots',
    'tax riots',
    'anti-enclosure riots',
    'political mobs',
    'militia raids',
    'deserters',
    'martial law',
    'siege',
    'bombardment',
    'hostage taking',
    'forced quartering',
    'burning by retreating armies',
    'horse theft by soldiers',
    'confiscation for the war effort',
    'war taxes',
    'loss of trade to war',
    'blocked harbors',
    'news from the front',
    'mass graves',
    'massacre',
    'wounded veterans begging',
    'returning soldiers with trauma',
    'lawless borderlands',
    'severe winter',
    'late frost',
    'early frost',
    'drought',
    'hailstorms',
    'heavy rain at harvest',
    'flooding',
    'river overflow',
    'mud roads',
    'ice roads',
    'fog on the road',
    'storms at sea',
    'gales',
    'lightning strikes',
    'thunderstorms',
    'roof collapse under snow',
    'frozen wells',
    'failed springs',
    'forest fires',
    'peat fires',
    'barn fires from lightning',
    'heat waves',
    'cold snaps',
    'wind destroying fences',
    'crop blight after rain',
    'smoke-filled skies',
    'poor visibility at night',
    'rough tides',
    'storm surge',
    'harbor damage',
    'flooded cellars',
    'rotting stored grain',
    'frost-bitten vines',
    'windmill damage',
    'broken levees',
    'eroded roads',
    'washed-out bridges',
    'blown-down chimneys',
    'branch falls',
    'landslides',
    'avalanches',
    'dry wells',
    'swollen rivers',
    'drifting snow',
    'damaging sleet',
    'unseasonable weather',
    'hail ruining roofs',
    'trees uprooted',
    'fires spreading through a town',
    'harsh weather ruining travel',
    'broken wagon wheels',
    'axle failure',
    'horse lameness',
    'horsebolting',
    'falling from a horse',
    'bad harnesses',
    'unshod horses',
    'coach overturning',
    'coach robbery',
    'getting lost on the road',
    'wrong turn at a crossroads',
    'bad maps',
    'dark roads',
    'unsafe inns',
    'bedbugs at inns',
    'stolen saddlebags',
    'stolen luggage',
    'missing a boat',
    'missing a coach',
    'ferry accidents',
    'bridge collapse',
    'river crossing danger',
    'capsizing in a river',
    'shipwreck',
    'sudden ship leak',
    'crew mutiny',
    'pirates at sea',
    'quarantine at port',
    'customs seizure',
    'bribing officials',
    'incorrect travel papers',
    'boggy lanes',
    'frozen ruts',
    'poor lantern oil',
    'lost horses',
    'cart wheel ruts',
    'broken ship rigging',
    'splintered masts',
    'smuggler trouble',
    'road bandits',
    'innkeeper cheating',
    'night travel',
    'colliding carts',
    'flooded fords',
    'unsafe ferries',
    'port disease checks',
    'delayed letters',
    'arriving after dark',
    'no spare horses',
    'overloaded wagons',
    'house fire',
    'chimney fire',
    'curtain catching fire',
    'candle overturning',
    'oil lamp spill',
    'roof thatch igniting',
    'smoke inhalation',
    'fire spreading to neighbors',
    'collapsed ceiling',
    'rotted beams',
    'leaky roof',
    'damp walls',
    'mold',
    'rats in the pantry',
    'mice in the grain',
    'ants in sugar',
    'beetles in flour',
    'food spoilage',
    'milk souring',
    'meat turning bad',
    'smoked meat ruining',
    'water barrel contamination',
    'broken hearth',
    'cold hearth',
    'no firewood',
    'broken cookware',
    'cracked dishes',
    'lost house keys',
    'doors left unbarred',
    'window shutters failing',
    'thieves entering at night',
    'servants stealing',
    'livestock wandering in',
    'chickens in the house',
    'smoky rooms',
    'bad ventilation',
    'smothering from coal',
    'ashes scattering',
    'wells going dry',
    'cistern contamination',
    'ice in the pipes',
    'washing day accidents',
    'burns from the hearth',
    'knife cuts in the kitchen',
    'accidental poisoning',
    'children tipping over pots',
    'cellar flooding',
    'stairs collapsing',
    'floorboards giving way',
    'falling candles',
    'being sent to the poorhouse',
    'being disowned by kin',
    'losing the family homestead',
    'maternal death',
    'child illness',
    'children wandering off',
    'runaway children',
    'runaway servants',
    'marriage refusal',
    'broken engagement',
    'spouse infidelity',
    'marital conflict',
    'domestic violence',
    'drunken relatives',
    'family disgrace',
    'bastardy scandal',
    'heirs quarrelling',
    'inheritance disputes',
    'being cut off in a will',
    'old age without care',
    'widowhood',
    'widowerhood',
    'orphanhood',
    'losing a parent',
    'losing a sibling',
    'losing a child',
    'losing a spouse',
    'son conscripted',
    'daughter seduced',
    'daughter pregnant out of wedlock',
    'son squandering the estate',
    'daughter eloping',
    'son joining criminals',
    'family name ruined',
    'household authority slipping away',
    'aging alone',
    'no one to bury you',
    'children failing to support parents',
    'marrying beneath one’s station',
    'arranged marriage to a stranger',
    'in-law conflict',
    'overbearing parents',
    'disobedient apprentices',
    'family curse rumors',
    'miscommunication between kin',
    'hearing bad news by letter',
    'family feuds',
    'estranged relatives',
    'inheritance from a contested estate',
    'no heirs',
    'damnation',
    'hellfire',
    'dying unshriven',
    'burial without rites',
    'excommunication',
    'heresy accusations',
    'witchcraft',
    'being cursed',
    'the evil eye',
    'ghosts',
    'haunted houses',
    'omens in the sky',
    'comets as portents',
    'eclipses as signs',
    'divine punishment',
    'failed prayers',
    'bad luck on holy days',
    'blasphemy charges',
    'possession',
    'sinful thoughts',
    'moral corruption',
    'witch trials',
    'midwife superstitions',
    'broken mirrors',
    'black cats crossing the path',
    'salt spilled at table',
    'knocking on wood',
    'bells ringing at odd hours',
    'funeral omens',
    'dreams of death',
    'seeing a shroud in a dream',
    'corpse candles',
    'restless graves',
    'unbaptized death',
    'infants dying before baptism',
    'holy relics being ignored',
    'Sunday work',
    'prayer not heard',
    'temple censure',
    'sermon shaming',
    'supernatural retribution',
    'curses from beggars',
    'maledictions by enemies',
    'evil dreams',
    'devilish temptation',
    'graveyard spirits',
    'signs from heaven',
    'bad harvest seen as judgment',
    'accident interpreted as punishment',
    'fear of final judgment',
    'pickpockets',
    'burglary',
    'housebreaking',
    'arson',
    'murder',
    'assault',
    'kidnapping',
    'mugging',
    'false arrest',
    'imprisonment for debt',
    'public shaming',
    'stocks',
    'pillory',
    'whipping',
    'branding',
    'transportation to colonies',
    'hanging',
    'gallows terror',
    'corrupt magistrates',
    'false testimony',
    'perjury',
    'blackmail',
    'extortion',
    'forged documents',
    'forged signatures',
    'stolen property accusations',
    'search of the home',
    'night watch suspicion',
    'constable harassment',
    'bribe demands',
    'informers',
    'spy networks',
    'smuggling charges',
    'tax evasion charges',
    'treason trials',
    'sedition accusations',
    'unjust fines',
    'seizure of goods',
    'confiscated inheritance',
    'court delays',
    'costly legal fees',
    'witnesses disappearing',
    'jail fever',
    'chain gangs',
    'hard labor',
    'execution for theft',
    'being framed for a crime',
    'being accused by a neighbor',
    'mob justice',
    'corporal punishment',
    'loss of reputation',
    'gossip',
    'scandal',
    'being seen as poor',
    'being seen as foolish',
    'being seen as rude',
    'not marrying well',
    'social exclusion',
    'being laughed at in temple',
    'clothes being unfashionable',
    'wearing the wrong color',
    'bad table manners',
    'wrong speech before superiors',
    'failing etiquette',
    'lack of polish',
    'ignorance of customs',
    'not having a dowry',
    'losing a patron',
    'patron betrayal',
    'falling out of favor',
    'public ridicule',
    'being called common',
    'being called uncultured',
    'being cheated in trade',
    'appearing desperate',
    'being overfamiliar',
    'being snubbed',
    'losing a title',
    'failing to greet properly',
    'not bowing enough',
    'bowing too much',
    'wrong hat etiquette',
    'stained cuffs',
    'worn shoes',
    'bad handwriting',
    'misspelled letters',
    'embarrassment at dinner',
    'embarrassment in public',
    'rumors in the market',
    'family scandal in town',
    'being talked about by servants',
    'being judged by neighbors',
    'not belonging to the right circle',
    'being mistaken for a servant',
    'speaking out of turn',
    'showing ignorance of Latin',
    'being mocked for accent',
    'lack of refinement',
    'romantic rejection',
    'humiliation before peers',
]
        all_petty_fears = [
    "having a candle gutter out before finishing a letter",
    "getting ink on a cuff",
    "a wig slipping out of place in company",
    "powder from a wig settling on a dark coat",
    "a bootlace snapping in the street",
    "mud splashing onto a hem",
    "tea going lukewarm",
    "bread arriving stale",
    "butter melting too quickly",
    "a servant announcing a visitor at the wrong moment",
    "a chair leg wobbling during dinner",
    "a pocket watch running slow",
    "a quill blotting the page",
    "wax sealing a letter badly",
    "a letter being read by the wrong eyes",
    "smoke clinging to a coat",
    "a ribbon fraying at the edge",
    "a button coming loose at temple",
    "a candle dripping onto the tablecloth",
    "a bonnet being caught by the wind",
    "a hat brim bending in the rain",
    "a powder tin tipping over",
    "a comb breaking in the hair",
    "a stocking laddering at an awkward moment",
    "shoe buckles shining too brightly",
    "shoe buckles not shining enough",
    "a fan being left behind at an assembly",
    "a cold soup being served too cold",
    "a hot pie arriving burnt at the crust",
    "a roast being carved badly",
    "too much salt in the broth",
    "not enough pepper at table",
    "a guest arriving before the house is aired",
    "a guest arriving after the food has gone dry",
    "a neighbor seeing the laundry on the line",
    "rain soaking freshly washed linen",
    "a napkin being too coarse",
    "a fork tines bending",
    "a spoon clinking too loudly",
    "a teacup handle feeling too hot",
    "a teacup handle feeling too fragile",
    "spilled tea on a waistcoat",
    "sugar clumping in the bowl",
    "a loaf being cut unevenly",
    "a goose quill scratching too hard",
    "a ribbon bow being tied crooked",
    "a bonnet ribbon coming untied in public",
    "a wig being judged too plain",
    "a wig being judged too elaborate",
    "a coat lining showing at the cuff",
    "a sleeve getting caught on a nail",
    "a hem catching in a stair tread",
    "a stair creaking underfoot in a quiet house",
    "a floorboard squeaking while sneaking past relatives",
    "a door latch rattling loudly",
    "a door not latching at all",
    "a servant hearing a private remark",
    "a child repeating an unwise comment",
    "a footman dropping a tray",
    "a maid opening the wrong drawer",
    "a chamber pot being fuller than expected",
    "a room smelling faintly of smoke",
    "a room smelling faintly of damp",
    "a room smelling faintly of cabbage",
    "a fireplace going out too soon",
    "a fire burning too hot and drying the air",
    "a coal scuttle being empty",
    "a kettle singing before anyone is ready",
    "a kettle boiling over",
    "a candle wick smoking",
    "a candle wick being too short",
    "lamp oil running low",
    "a matchless house on a dark evening",
    "a muddy road ruining a polished shoe",
    "a cart wheel hitting a stone",
    "a carriage arriving late",
    "a carriage arriving too early",
    "a horse flicking mud onto a coat",
    "a horse refusing to stand still",
    "a saddle girth loosening",
    "a hatbox being crushed in transit",
    "a trunk latch failing",
    "a trunk being packed badly",
    "a parcel opening in the rain",
    "a parcel arriving with a dent",
    "a ribbon on a parcel being tied badly",
    "a lock sticking when one is in a hurry",
    "a key being lost in the grass",
    "a key snapping in the lock",
    "a pocket being cut by a rough seam",
    "coins slipping through a hole in the pocket",
    "small change being short at the market",
    "a shopkeeper giving too much back",
    "a shopkeeper giving too little back",
    "finding the scales suspiciously adjusted",
    "eggs cracking before they reach home",
    "milk souring overnight",
    "cream being thinner than promised",
    "fish smelling too strongly by noon",
    "apples bruising in the basket",
    "pears ripening all at once",
    "plums staining the fingers",
    "cherries attracting flies",
    "flies gathering around the jam",
    "ants finding the sugar",
    "a wasp entering the parlor",
    "a mouse in the pantry",
    "a rat near the cellar stairs",
    "a cat upsetting the milk jug",
    "a dog barking at the wrong guest",
    "a rooster crowing before dawn",
    "a hen laying in an inconvenient place",
    "a goose hissing at the neighbor",
    "a draft blowing out the cards",
    "a card turned up by clumsy fingers",
    "a dice cup rattling too loudly",
    "a losing hand being noticed by the whole table",
    "a candle reflected poorly in the mirror",
    "a mirror showing a bad hairline",
    "a face powder appearing chalky",
    "rouge being applied too heavily",
    "a wig pin poking the scalp",
    "a collar scratching the neck",
    "a cravat tied more neatly on another man",
    "a cuff being less lacey than expected",
    "a sleeve being too tight at dinner",
    "a waistcoat buttons pulling",
    "a coat button popping off",
    "a hem being an inch too short",
    "a hem being an inch too long",
    "a stain on a tablecloth",
    "a stain on a white glove",
    "a stain on a sleeve",
    "a smear on a looking glass",
    "dust on a mantelpiece",
    "dust on a Bible cover",
    "dust on a hat brim",
    "dust on the furniture after only one day",
    "a housemaid leaving a footprint on the stairs",
    "a boot track in the hallway",
    "a wet umbrella dripping on the floor",
    "an umbrella turning inside out",
    "a parasol catching on a branch",
    "a ribbon hatpin going missing",
    "a thimble rolling under the bed",
    "a needle pricking the finger",
    "thread knotting itself endlessly",
    "a seam splitting just before leaving home",
    "a hem unraveling in public",
    "a sleeve being mended too visibly",
    "patches not matching the cloth",
    "lace looking slightly yellow",
    "linen being too rough after washing",
    "soap leaving a residue",
    "laundry coming back unevenly pressed",
    "iron marks on a shirt",
    "a shirtfront wrinkling on the way to temple",
    "a collar wilting in the heat",
    "a coat smelling of horse stable",
    "a coat smelling of fireplace ash",
    "a coat smelling of damp wool",
    "a wig smelling faintly of powder and old smoke",
    "a hat ribbon being the wrong shade",
    "a fan breaking during polite conversation",
    "a glove tearing while being put on",
    "a glove missing one finger",
    "a glove pair not matching perfectly",
    "a handkerchief being too plain",
    "a handkerchief being too embroidered",
    "a pocket mirror cracking",
    "a snuffbox lid not closing properly",
    "snuff spilling in a pocket",
    "a pinch of snuff going up the nose too sharply",
    "a cough interrupting a speech",
    "a sneeze during a solemn moment",
    "a hiccup at the dinner table",
    "a yawn in the presence of a superior",
    "a blush showing through face powder",
    "a hand tremor while signing a note",
    "a signature looking childish",
    "a page being folded at the corner",
    "a page being dog-eared by someone else",
    "a book binding cracking",
    "a book page torn by rough handling",
    "a spot of wine on a favorite book",
    "a spilled candle wax on a letter",
    "a letter arriving without proper salutation",
    "a salutation sounding too familiar",
    "a salutation sounding too stiff",
    "a calling card being left face down",
    "a calling card being bent at the corner",
    "a visitor staying one cup of tea too long",
    "a visitor leaving after only one cup of tea",
    "a neighbor asking after the family income",
    "a cousin asking to borrow a carriage",
    "an aunt commenting on the upholstery",
    "an uncle criticizing the roast",
    "a younger sibling borrowing a coat without permission",
    "a child smudging a clean sleeve",
    "a child asking embarrassing questions at table",
    "a nursemaid allowing too much noise",
    "a tutor correcting a word in public",
    "a clergyman noticing a stain",
    "a magistrate recognizing a familiar face",
    "a landlord inspecting the shutters",
    "a tenant complaining about the draft",
    "a rent receipt being mislaid",
    "a tax notice being delayed",
    "a bill being taller than expected",
    "a creditor appearing at the door",
    "a tradesman arriving before breakfast",
    "a tradesman arriving after dinner",
    "a tailor promising a fitting too soon",
    "a tailor asking for more cloth",
    "a cobbler making the toes too narrow",
    "a milliner misunderstanding the order",
    "a barber cutting the sideburns unevenly",
    "a barber talking too much about politics",
    "a barber not talking enough about the weather",
    "a doctor arriving with a stern face",
    "a dentist's pinch being sharper than expected",
    "a physician recommending rest at the wrong time",
    "a pharmacist mixing the draught badly",
    "a nostrum tasting worse than medicine should",
    "a bath being too hot",
    "a bath being too cold",
    "bathwater cooling before one is finished",
    "soap slipping into the tub",
    "a towel being rough on the skin",
    "a razor nicking the chin",
    "a shaving mirror fogging",
    "a barber’s apron scratching the neck",
    "a hair ribbon snagging in a comb",
    "a braid coming loose during the day",
    "a curl refusing to stay in place",
    "a curl becoming too frizzy in damp weather",
    "a powdered wig being ruined by rain",
    "a hat getting bird droppings",
    "a coat getting soot from a chimney",
    "a fresh shirt smelling faintly of the washhouse",
    "a candle stub too short to be useful",
    "a clock striking at the wrong moment",
    "a temple bell starting one's walk too late",
    "a watch chain catching on a button",
    "a pocket square falling out",
    "a shoe tongue folding awkwardly",
    "a heel coming loose",
    "a buckle pin being hard to fasten",
    "a neckcloth knot never looking right",
    "a cravat appearing too fashionable",
    "a cravat appearing not fashionable enough",
    "a plain dress being called dull",
    "a bright dress being called vulgar",
    "a gown wrinkling from sitting too long",
    "a cloak being too heavy indoors",
    "a cloak being too light outdoors",
    "a shawl slipping from the shoulders",
    "a parasol shading the wrong angle",
    "a satchel strap fraying",
    "a notebook filling up too quickly",
    "a ledger page being spoiled by a blot",
    "a receipt being folded and lost",
    "a postage stamp equivalent being insufficient",
    "a messenger misremembering the address",
    "a package being tied with weak string",
    "string snapping at the worst time",
    "a tin of biscuits opening upside down",
    "a jar lid refusing to budge",
    "a lid popping off suddenly",
    "a cork crumbling in the bottle",
    "wine being served a little too warm",
    "ale being served a little too flat",
    "tea leaves floating in the cup",
    "coffee grounds reaching the mouth",
    "a spoon leaving a metallic taste",
    "porridge forming lumps",
    "custard turning thin",
    "jam too runny on the bread",
    "jam too thick to spread",
    "a pie crust breaking unevenly",
    "a pie filling escaping onto the plate",
    "a trifle wobbling too much",
    "a pudding not setting properly",
    "a pudding setting too firmly",
    "a roast carving into dry slices",
    "gravy turning lumpy",
    "a soup spoon being too shallow",
    "a table setting being asymmetrical",
    "a napkin ring being missing",
    "a centerpiece blocking conversation",
    "flowers wilting before dinner",
    "flowers shedding petals on the floor",
    "a cat stealing cream from the sideboard",
    "a dog begging too insistently",
    "a bird in the courtyard making a mess",
    "a horsehair sofa scratching the arms",
    "a stool wobbling under a visitor",
    "a rug curling at the edge",
    "a curtain cord tangling",
    "a curtain letting in too much light",
    "a curtain blocking too much light",
    "a basin cracking during washing",
    "a jug leaking from the spout",
    "a pitcher handle feeling loose",
    "a teapot lid rattling",
    "a sugar tongs slipping from the hand",
    "a butter knife not spreading smoothly",
    "a carving knife dulling too soon",
    "a knife handle feeling greasy",
    "a fork prong bending while eating fish",
    "a spoon reflecting an unflattering face",
    "a plate chipping at the rim",
    "a glass clouding after washing",
    "a goblet appearing too ornate",
    "a napkin ring being engraved with the wrong initials",
    "a basket handle giving way",
    "a basket of eggs being set down too hard",
    "a basket of fruit being admired but not bought",
    "a purse clasp opening accidentally",
    "a coin purse being too small",
    "a ribbon of coins jangling loudly",
    "a receipt book being mislaid in the study",
    "a drawer sticking when one is searching for receipts",
    "a key hole being filled with dust",
    "a cabinet door creaking open",
    "a window sash not staying up",
    "a window latch being stubborn",
    "a shutter banging in the wind",
    "a storm arriving after the washing is done",
    "a drizzle ruining a market trip",
    "a fog making the street look dirtier",
    "a cold draft under the door",
    "a summer fly in the bedroom",
    "a mosquito finding the ear",
    "a bed curtain tangling in the night",
    "a pillow going flat",
    "a mattress sagging in the middle",
    "a blanket slipping to the floor",
    "a nightcap coming off while sleeping",
    "a chamber candle burning too low",
    "a chamber candle smoke staining the wall",
    "a bed warmer being too hot",
    "a bedside table being cluttered",
    "a washbasin being too small",
    "a nightgown hem getting damp",
    "a slipper disappearing under the bed",
    "a slipper sole wearing thin",
    "a quilt being prettier than comfortable",
    "a quilt being warmer than the season requires",
    "a pillow seam opening",
    "a sheet scratchily starched",
    "a linen press smelling of lavender too strongly",
    "a wardrobe door not shutting flush",
    "a drawer full of folded things sliding out",
    "a sewing basket spilling its contents",
    "a spool of thread rolling away",
    "a skein of yarn tangling into knots",
    "a knitting needle slipping from the lap",
    "a stocking being mended with a thread too visible",
    "a child’s toy making noise during a serious talk",
    "a bark from the dog waking the household",
    "a rooster in the neighbor’s yard sounding offended",
    "a bell rope being pulled too hard",
    "a temple pew being occupied by someone inconvenient",
    "a pew cushion being lumpy",
    "a hymn starting in the wrong key",
    "a prayer book being forgotten at home",
    "a sermon running longer than planned",
    "a parishioner looking at one's hat",
    "a powdered nose shining under temple light",
    "a fan making a distracting flutter",
    "a carriage curtain not closing fully",
    "a seat in the coach being springy",
    "a lane being too rutted for comfort",
    "a bridge shaking under wheels",
    "a ferry rocking more than expected",
    "a tavern bench being sticky",
    "a tavern mug being chipped",
    "a tavern fire being smoky",
    "a tavern bill being written unclearly",
    "a stranger knowing too much about one's business",
    "a stranger standing too close in conversation",
    "a handshake feeling damp",
    "a bow being returned half-heartedly",
    "a social call lasting a minute too long",
    "a social call ending before the proper tea",
    "a compliment sounding insincere",
    "a rumor starting from a careless remark",
    "a phrase being repeated in the wrong company",
    "a private note being handled roughly",
    "a diary being opened by the wrong person",
    "a locked box being pried at",
    "a latch being left undone overnight",
    "a curtain being drawn back by a draft",
    "a mirror catching a bad angle",
    "a portrait hanging slightly crooked",
    "a clock face being dusty",
    "a mantel clock ticking too loudly",
    "a pocket compass pointing uncertainly",
    "a road sign being hard to read in fog",
    "a guide forgetting the turn",
    "a map tearing along a fold",
    "a spill ruining the margin of a map",
    "a bridge toll being higher than expected",
    "a ferry master being in a poor mood",
    "a stable boy giving a vague answer",
    "a coachman taking a shortcut",
    "a horse sweating through the harness",
    "a saddle blanket slipping",
    "a bridle buckle coming undone",
    "a wheel rut deep enough to splash",
    "a puddle hiding a stone",
    "a street vendor shouting at the wrong moment",
    "a market crowd pressing too close",
    "a purse string knot being impossible",
    "a bracelet clasp breaking",
    "a ring slipping in cold weather",
    "a brooch pin pricking the skin",
    "a necklace catching on lace",
    "a chain going dull",
    "a tablecloth hanging unevenly",
    "a napkin ring arriving engraved incorrectly",
    "a decanter clouding at the bottom",
    "a dessert spoon being too small",
    "a saucer wobbling",
    "a china cup having a hairline crack",
    "a teapot spout dripping",
    "a sugar loaf crumbling too much",
    "a loaf of bread being sliced too soon",
    "a pie being admired by the guests before being served",
    "a roast cooling while people converse",
    "a soup course arriving after the appetite fades",
    "a dessert course being too elaborate",
    "a song at table running on too long",
    "a host telling the same story twice",
    "a guest telling a better story once",
    "a bad seat at the theatre",
    "a candle obstructing the view at a performance",
    "a costume seam showing under the lantern light",
    "a public applause arriving out of time",
    "a hat being set down where someone might sit on it",
    "a pet scratching at the door during a conversation",
    "a servant forgetting to bring the candles",
    "a broom leaving streaks on the floor",
    "a brush shedding bristles",
    "a bucket handle pinching the hand",
    "a washline snapping in the wind",
    "a peg falling into the grass",
    "a patch of ink on the fingers",
    "a fresh manicure being ruined by chores",
    "a pearl button loosening",
    "a lace cuff catching on jewelry",
    "a kerchief slipping from the pocket",
    "a reticule opening at the seam",
    "a small bag feeling too empty",
    "a ledger not balancing by one penny",
    "a recipe being copied wrongly",
    "a misunderstood invitation",
    "a reply card arriving in the wrong hand",
    "a candle flame flickering during a proposal",
    "a fan snapping shut during a compliment",
    "a bonnet ribbon being too stiff",
    "a shawl fringe tangling in the carriage wheel",
    "a stirrup leather creaking suspiciously",
    "a powdered face sweating in the noon heat",
    "a damp shoe remaining damp all day",
    "a wool coat itching the wrists",
    "a silk stocking snagging on a nail",
    "a child’s shoe being a half-size too large",
    "a servant’s answer being too curt",
    "a maid’s answer being too cheerful",
    "a footman’s uniform being less crisp than the neighbor’s",
    "a cook’s pie being slightly overbrowned",
    "a baker’s loaf being slightly underbaked",
    "a butcher trimming too much fat",
    "a grocer wrapping goods sloppily",
    "a shop bell ringing while one is choosing",
    "a customer cutting in line",
    "a letter being answered too formally",
    "a letter being answered too informally",
    "a compliment mentioning one's age",
    "a compliment mentioning one's waist",
    "a compliment mentioning one's handwriting",
    "a compliment mentioning one's posture",
    "a recital of names done badly",
    "a dance partner stepping on the hem",
    "a dance partner having cold hands",
    "a dance partner smelling of snuff",
    "a dance partner bowing too low",
    "a dance partner bowing not low enough",
    "a gossiping aunt at the punch bowl",
    "a nephew laughing at the wrong remark",
    "a niece repeating family business",
    "a cousin arriving with a noisy trunk",
    "a neighbor borrowing too much sugar",
    "a neighbor returning borrowed sugar in a damp packet",
    "a servant returning with the wrong ribbon",
    "a messenger forgetting the seal",
    "a page boy smudging the page",
    "a secretary sharpening a quill too much",
    "a quill feather shedding on the desk",
    "a desk drawer jammed with old bills",
    "a ledger being written in the wrong column",
    "a blotter not soaking fast enough",
    "a sealing wafer failing to stick",
    "a wax seal being cracked in transit",
    "a crest being stamped upside down",
    "a monogram being embroidered crookedly",
    "a ribbon color fading in the sun",
    "a wash color bleeding into white fabric",
    "a button losing its shine",
    "a glove box being left open",
    "a smell of damp paper in the study",
    "a stack of pamphlets toppling",
    "a newspaper arriving with a torn corner",
    "a pamphlet being too long to read before supper",
    "a sermon pamphlet being too earnest",
    "a political broadside being too loud",
    "a public square being too crowded",
    "a clerk writing one's name incorrectly",
    "a name being mispronounced at assembly",
    "a title being forgotten in a letter",
    "a title being used where none is due",
    "a misaddressed parcel",
    "a poorly folded map",
    "a snapped ribbon bookmark",
    "a tea cake being too dry",
    "a sponge cake collapsing",
    "a custard skin forming too soon",
    "a preserved lemon being too bitter",
    "a table salt cellar being empty",
    "a pepper mill being clogged",
    "a vinegar bottle smelling too sharp",
    "a cheese being too hard to cut",
    "a cheese being too soft to serve neatly",
    "a basket liner being stained",
    "a napkin ring not matching the set",
    "a tea tray creaking under weight",
    "a waiter spilling a drop and no more",
    "a footpath too narrow for a polite pass",
    "a hedge clipping left unfinished",
    "a garden hose not yet invented, but still the water bucket being awkward",
    "a flower vase tipping slightly",
    "a pot of ink being left uncapped",
    "a wet brush leaving a mark on the floor",
    "a stack of plates being carried too high",
    "a cat settling on freshly folded clothes",
    "a mouse nibbling at the corner of a letter",
    "a stain from sealing wax on a glove",
    "a candle snuffer being misplaced",
    "a tiny tear in the lace",
    "a hem being stepped on by the next person in line",
    "a household account off by one shilling",
    "a key labeled wrongly",
    "a valet mixing up two hats",
    "a shawl catching on a latch",
    "a sleeve button being oddly tarnished",
    "a teacup saucer not matching the cup",
    "a table leg scratching the floor",
    "a chair cushion slipping sideways",
    "a cabinet smelling of cedar and mildew",
    "a drawer full of lavender sachets gone stale",
    "a basket of clean laundry being set on a dusty chair",
    "a glass of cordial being too sweet",
    "a biscuit tin being almost empty",
    "a spoon left in the honey pot",
    "a servant forgetting the second helping",
    "a candle placed too near the curtain",
    "a curtain rod bending slightly",
    "a lamp chimney smoking",
    "a patch on the elbow being obvious",
    "a buttonhole fraying before supper",
    "a set of cards being missing one ace",
    "a book spine cracking at the wrong chapter",
    "a page turning itself in the draft",
    "a horsehair wig itching all evening",
    "a rose in the buttonhole drooping early",
    "a buckle reflecting the light into someone's eyes",
    "a lantern going dim at the garden gate",
    "a note being folded the wrong way",
    "a ribbon being tied with the tails unequal",
    "a pebble in the shoe",
    "a rain spot on a freshly brushed hat",
    "a smudge on the looking glass",
    "a scratch on a polished table",
    "a chipped teacup kept for guests",
    "a damp page in a borrowed book",
    "a whispered remark being overheard by a cousin",
    "a too-loud laugh in a drawing room",
    "a suppressed cough becoming obvious",
    "a lace cuff catching on a ring",
    "a letter folded into too many parts",
    "a carriage step being too high for comfort",
    "a cloak clasp failing in the wind",
    "a draft from the keyhole",
    "a hat feather bending",
    "a boot polish giving off too much shine",
    "a gown train gathering too much dust",
    "a wig box being opened by mistake",
    "a needlebook being left at home",
    "a ribbon spool unraveling on the floor",
    "a wine stain on a napkin",
    "a smirk from an acquaintance at the wrong time",
    "a servant hearing the wrong portion of a conversation",
    "a letter being delivered after dusk",
    "a fresh loaf being sliced unevenly",
    "a teacup ring on a polished side table",
    "a rain barrel overflowing",
    "a damp fireplace ash smell in the morning",
    "a muddy boot print on the threshold",
    "a shawl catching a pin",
    "a pin being left on the floor",
    "a trinket box not quite closing",
    "a drawer front showing fingerprints",
    "a canary singing too early",
    "a clock winding down before the hour",
    "a candle wick falling into the wax",
    "a tea strainer being too coarse",
    "a fruit knife being too small",
    "a tray being too heavy to carry gracefully",
    "a table setting being a fraction off-center",
    "a folded napkin not standing properly",
    "a stray hair on a clean collar",
    "a lint brush missing a patch",
    "a powder puff leaving uneven coverage",
    "a blot on the margin of a letter",
    "a tail of a ribbon being longer than the other",
    "a lace edging being slightly crooked",
    "a cravat smelling faintly of starch",
    "a bookplate being pasted askew",
    "a borrowed object returned slightly later than agreed",
    "a glass pane rattling in the wind",
    "a window curtain snagged on the hook",
    "a chamber pot being emptied at the wrong time",
    "a footstep heard on the stairs when alone",
    "a stranger asking directions to one's own house",
    "a parcel tied with thread that looks too thin",
    "a recipe note stained by butter",
    "a folded letter too stiff to fit the pocket",
    "a chair back being warmer than expected",
    "a teacup being warmer than expected",
    "a bonnet box being crushed under luggage",
    "a street crossing being more crowded than desirable",
    "a puddle hiding horse manure",
    "a fresh white glove touching the wrong surface",
    "a candle wick sputtering during a reading",
    "a ribbon color chosen one shade too late",
    "a servant forgetting the extra plate",
    "a guest noticing the cracked plate",
    "a lace hem brushing wet ground",
    "a ring catching on embroidery",
    "a sleeve smelling faintly of kitchen smoke",
    "a damp newspaper curling at the edges",
    "a package label smudging beyond recognition",
    "a bonnet box ribbon untying itself",
    "a teacup saucer appearing after the tea is poured",
    "a hairpin falling into the lap",
    "a shawl pin not matching the rest",
    "a clock being wound the wrong direction",
    "a candle being snuffed too early",
    "a tiny tear in a favorite glove",
    "a rust spot on a scissors blade",
    "a basket liner slipping inside the basket",
    "a coat pocket found to be empty when needed",
    "a note being shorter than decorum demands",
    "a reply being longer than anyone asked for",
    "a laugh arriving too late",
    "a silence lasting too long",
    "a tea spoon being stained by the cup",
    "a tablecloth smelling of soap",
    "a curtain lace being moth-bitten",
    "a moth in the wardrobe",
    "a smoldering ash in the grate",
    "a kettle handle heating unexpectedly",
    "a pie dish too hot to touch",
    "a ribbon bow being uneven after all that care",
    "a collar point curling up",
    "a cufflink falling into the wash basin",
    "a pocket handkerchief disappearing into a sleeve",
    "a brooch clasp failing over a deep bow",
    "a pearl string looking too tight",
    "a feather quill splitting at the tip",
    "a proper letter beginning with the wrong greeting",
    "a ledger being closed before the last item is entered",
    "a soup tureen being lifted without warning",
    "a napkin stained by berries",
    "a basket lid coming loose in the lane",
    "a key ring jangling in temple",
    "a shoe polish tin opening in a coat pocket",
    "a biscuit crackling too loudly in a quiet room",
    "a plaster wall shedding dust onto a mantle",
    "a pigeon roosting where it should not",
    "a mouse scratching in the wall at night",
    "a draft moving the paper just as one writes",
    "a quill spluttering black ink at the wrong moment",
    "a laced boot needing to be retied twice",
    "a hat brush leaving streaks",
    "a tea towel mislaid after washing up",
    "a neighbor glancing at the wrong window",
    "a servant answering a question too frankly",
    "a visitor wearing stronger perfume than the room can bear",
    "a ribbon on a bonnet being the wrong length",
    "a coat sleeve catching candle soot",
    "a coat hem collecting dust from the street",
    "a table corner being sharper than expected",
    "a drawer knob coming off in the hand",
    "a latch clicking shut on the wrong room",
    "a fresh loaf being cut before it cools",
    "a spoon handle sticking to sugar syrup",
    "a cup saucer warming the fingers",
    "a shawl edge coming loose",
    "a candle ember falling onto the hearth rug",
    "a tiny hole in a shirtfront",
    "a comb tooth missing",
    "a button lost in the carpet",
    "a pin cushion overfilled",
    "a lace collar needing one more wash",
    "a family portrait showing a bad haircut",
    "a mirror revealing a smudge from the cheek",
    "a parcel tied with insufficient string",
    "a folded napkin refusing to hold its shape",
    "a china cabinet door not quite aligned",
    "a faint smell of cabbage in the parlor",
    "a puddle near the doorstep",
    "a muddy cane tip on a polished floor",
    "a ribbon end curling the wrong way",
    "a quill delivered with a split nib",
    "a candleholder with a sticky base",
    "a sugar spoon with tarnish",
    "a soft chair making a rude noise when seated",
    "a hem brushing candle wax",
    "a button under tension",
    "a ribbon knot loosening during a bow",
    "a powder box being nearly empty",
    "a wig stand looking too conspicuous",
    "a stack of folded linens toppling",
    "a linen press door remaining ajar",
    "a curtain tassel coming undone",
    "a tiny tear in the corner of a letter",
    "a stain on the back of a glove",
    "a candle wick bent sideways",
    "a coat hook being already occupied",
    "a wet shoe leaving a footprint",
    "a cup ring on a lacquered table",
    "a tea leaf clinging to the lip of the cup",
    "a spoon left at an improper angle",
    "a bonnet feather drooping",
    "a shoe tongue slipping under the laces",
    "a collar point poking out incorrectly",
    "a belt buckle scratching the waistcoat",
    "a pocket flap standing up",
    "a servant forgetting the carriage step",
    "a note folded with the wrong side outward",
    "a ribbon becoming dusty in the box",
    "a painted fan getting a crease",
    "a shawl catching on a nail in the stair",
    "a candle flame bending toward the draft",
    "a teacup saucer being slightly too small",
    "a knife handle feeling warm from the sun",
    "a fresh flower losing its scent by afternoon",
    "a polished shoe collecting one mark of mud",
    "a single stray thread on a new coat",
    "a whole room noticing one small fault"
]

        fears=[]
        petty_fears=[]

        x=randint(1,3)
        for i in range(x):
            n=randint(0,len(all_fears)-1)
            fears.append(all_fears[n])
        x=randint(0,4)
        for i in range(x):
            n=randint(0,len(all_petty_fears)-1)
            petty_fears.append(all_petty_fears[n])
        character_code["Fears"]["Major"]=fears
        character_code["Fears"]["Minor"]=petty_fears

        # More goals
        
        career_goals = [
    "Earn the respect of peers and superiors",
    "Secure long-term financial stability",
    "Master the skills of the trade",
    "Gain influence within the local community",
    "Advance to a position of greater authority",
    "Build a reputation for reliability and discipline",
    "Expand professional connections and alliances",
    "Increase personal independence through work",
    "Leave a lasting family legacy",
    "Acquire property or material wealth",
    "Become known for honesty and integrity",
    "Improve social standing through occupation",
    "Pass knowledge and expertise to apprentices",
    "Achieve recognition from influential figures",
    "Maintain steady and honorable employment",
    "Develop practical wisdom and judgment",
    "Contribute meaningfully to society",
    "Strengthen ties with guilds or institutions",
    "Avoid debt and financial ruin",
    "Create opportunities for future generations",
    "Be remembered for excellence in one’s craft",
    "Expand trade or business opportunities",
    "Gain favor with patrons or benefactors",
    "Demonstrate loyalty and dedication",
    "Attain a comfortable and orderly life",
    "Increase efficiency and productivity",
    "Protect and enhance personal reputation",
    "Adapt successfully to changing economic conditions",
    "Cultivate discipline and self-restraint",
    "Achieve a sense of personal fulfillment through work"
]
        health_goals_w = [
    "Maintain good general health",
    "Avoid illness and fever",
    "Keep a strong constitution",
    "Preserve daily energy",
    "Endure physical labor with ease",
    "Recover quickly from sickness",
    "Stay free from chronic weakness",
    "Support a healthy appetite",
    "Sleep soundly through the night",
    "Keep the body in proper balance",
    "Prevent frequent colds",
    "Remain fit for household duties",
    "Maintain a steady temperament",
    "Reduce the burden of fatigue",
    "Keep a clear mind and spirit",
    "Protect herself from contagion",
    "Stay well through the seasons",
    "Avoid extreme exhaustion",
    "Maintain strength during pregnancy",
    "Have a safe childbirth",
    "Recover well after childbirth",
    "Nurture children in good health",
    "Preserve fertility and vitality",
    "Avoid bodily pain and discomfort",
    "Keep a healthy complexion",
    "Preserve graceful posture",
    "Maintain proper digestion",
    "Avoid fainting and dizziness",
    "Prevent weakness in the limbs",
    "Keep regular bodily habits",
    "Remain resilient in hardship",
    "Sustain a wholesome daily routine",
    "Take in nourishing food",
    "Drink safely and sparingly",
    "Breathe clean air when possible",
    "Avoid polluted or foul spaces",
    "Keep warm in cold weather",
    "Avoid overheating in summer",
    "Maintain cleanliness of the body",
    "Protect the skin from irritation",
    "Prevent infection of wounds",
    "Heal small ailments before they worsen",
    "Avoid excessive sorrow or strain",
    "Keep a calm and steady frame of mind",
    "Preserve hearing and sight",
    "Avoid overwork",
    "Maintain modest physical activity",
    "Keep joints flexible",
    "Strengthen the back and shoulders",
    "Avoid swelling and inflammation",
    "Stay free from digestive distress",
    "Prevent headaches and migraines",
    "Avoid coughing fits",
    "Keep the throat in good condition",
    "Remain strong through winter",
    "Protect against drafts and dampness",
    "Keep the household from spreading sickness",
    "Maintain sound teeth and gums",
    "Avoid injury from heavy tasks",
    "Keep the pulse steady",
    "Support restful convalescence",
    "Use remedies wisely and sparingly",
    "Limit dependence on strong medicines",
    "Preserve bodily modesty and comfort",
    "Keep the monthly courses regular",
    "Avoid dangerous weakness after bleeding",
    "Maintain healthy blood",
    "Prevent loss of strength from poor diet",
    "Stay capable of caring for others",
    "Avoid long periods of confinement",
    "Preserve mobility in daily life",
    "Keep the hands free from pain",
    "Protect the feet from wear",
    "Endure travel without illness",
    "Remain healthy during busy seasons",
    "Keep the home environment healthful",
    "Avoid stale or unwholesome food",
    "Preserve a healthy weight for the time",
    "Guard against overindulgence",
    "Keep a disciplined routine",
    "Maintain composure under stress",
    "Avoid nervous agitation",
    "Strengthen resistance to disease",
    "Prevent recurring fevers",
    "Preserve youthful vigor",
    "Age with as little infirmity as possible",
    "Keep from becoming bedridden",
    "Retain independence in later life",
    "Stay useful to family and household",
    "Avoid long recovery from injury",
    "Support strong bones and limbs",
    "Protect against deformity",
    "Keep the body moving each day",
    "Avoid sedentary weakness",
    "Maintain a healthy voice",
    "Prevent loss of strength from grief",
    "Recover balance after childbirth",
    "Remain capable of daily work",
    "Keep a wholesome and orderly life",
    "Preserve life itself in good condition",
]
        health_goals_m = [
    "Maintain a strong constitution",
    "Avoid serious illness",
    "Preserve physical strength",
    "Remain capable of daily labor",
    "Endure long hours of work",
    "Recover quickly from injury",
    "Avoid chronic pain",
    "Keep a steady hand",
    "Maintain clear eyesight",
    "Preserve hearing",
    "Avoid fever and infection",
    "Remain fit for travel",
    "Maintain bodily balance",
    "Sleep deeply and consistently",
    "Keep a healthy appetite",
    "Avoid weakness of the limbs",
    "Maintain stamina through hardship",
    "Stay resilient during winter",
    "Avoid exhaustion from overwork",
    "Keep the back and joints strong",
    "Prevent swelling and inflammation",
    "Maintain healthy digestion",
    "Avoid stomach ailments",
    "Remain free from coughing fits",
    "Protect the lungs from illness",
    "Avoid excessive drinking",
    "Moderate use of tobacco",
    "Preserve clarity of mind",
    "Maintain emotional restraint",
    "Avoid melancholy and despair",
    "Keep nerves calm and steady",
    "Remain disciplined in routine",
    "Maintain cleanliness of body and clothing",
    "Prevent infection from wounds",
    "Heal quickly after accidents",
    "Avoid dangerous bleeding",
    "Maintain healthy circulation",
    "Keep teeth and gums in good condition",
    "Avoid debilitating headaches",
    "Maintain proper posture",
    "Protect against injury during labor",
    "Retain mobility with age",
    "Avoid becoming bedridden",
    "Remain independent in old age",
    "Maintain vigor and vitality",
    "Preserve reproductive health",
    "Remain capable of supporting a family",
    "Avoid disease during military service",
    "Stay healthy during voyages",
    "Endure poor weather conditions",
    "Avoid weakness from poor nutrition",
    "Consume wholesome food regularly",
    "Drink clean water or ale safely",
    "Avoid spoiled provisions",
    "Preserve healthy skin",
    "Protect hands from damage",
    "Maintain strong legs and feet",
    "Avoid lameness",
    "Keep the household free from sickness",
    "Protect family health through example",
    "Remain useful to community and trade",
    "Avoid overindulgence in food",
    "Maintain moderation in habits",
    "Stay active each day",
    "Avoid idleness and lethargy",
    "Maintain readiness for physical conflict",
    "Preserve endurance under stress",
    "Avoid collapse from heat or cold",
    "Strengthen resistance to disease",
    "Remain healthy through changing seasons",
    "Protect against epidemics",
    "Avoid confinement from illness",
    "Retain steady breathing",
    "Keep the heart strong",
    "Avoid trembling or shaking",
    "Preserve mental sharpness",
    "Remain alert and attentive",
    "Maintain confidence in physical ability",
    "Recover well after fever",
    "Avoid recurring ailments",
    "Protect the body from damp environments",
    "Keep warm and dry in winter",
    "Avoid infections from poor sanitation",
    "Maintain healthy sleep habits",
    "Preserve bodily comfort",
    "Avoid dependence on harsh medicines",
    "Use remedies with caution",
    "Maintain balance between labor and rest",
    "Avoid strain from heavy lifting",
    "Protect the body during dangerous work",
    "Remain capable of riding or walking long distances",
    "Preserve strength during famine or scarcity",
    "Avoid wasting illnesses",
    "Remain fit for leadership duties",
    "Maintain calm judgment under pressure",
    "Retain dignity in sickness and recovery",
    "Support healthy aging",
    "Avoid premature death",
    "Preserve life and usefulness",
    "Remain physically dependable",
    "Maintain overall bodily health"
]
        relationship_goals_w = [
    "Secure a stable marriage",
    "Earn the affection of a suitable husband",
    "Maintain harmony within the household",
    "Be regarded as a loyal wife",
    "Strengthen family alliances through marriage",
    "Preserve mutual respect in marriage",
    "Build trust with a spouse",
    "Raise obedient and healthy children",
    "Maintain strong ties with relatives",
    "Gain approval from in-laws",
    "Protect the family’s reputation",
    "Create a peaceful domestic environment",
    "Be viewed as dependable and virtuous",
    "Keep the household united during hardship",
    "Maintain affection over many years",
    "Avoid public scandal",
    "Encourage cooperation within the family",
    "Preserve modesty and dignity",
    "Support a husband’s ambitions and duties",
    "Be respected within the local community",
    "Strengthen bonds between generations",
    "Maintain close friendships with trusted women",
    "Be a source of comfort to loved ones",
    "Ensure children receive proper guidance",
    "Preserve family traditions and customs",
    "Keep disputes within the household controlled",
    "Earn praise for good conduct",
    "Remain faithful in marriage",
    "Gain security through dependable relationships",
    "Provide emotional stability to the household",
    "Maintain correspondence with distant family",
    "Cultivate good relations with neighbors",
    "Encourage loyalty among servants and dependents",
    "Avoid estrangement from family",
    "Protect loved ones from shame",
    "Be known for kindness and hospitality",
    "Maintain order during family difficulties",
    "Guide younger relatives wisely",
    "Ensure family members cooperate with one another",
    "Preserve affection between siblings",
    "Support widowed or struggling relatives",
    "Maintain respectful social conduct",
    "Avoid conflict with influential families",
    "Strengthen the family’s social standing",
    "Secure beneficial marriages for children",
    "Remain emotionally composed during disputes",
    "Be trusted with family matters",
    "Foster goodwill within the community",
    "Encourage honesty among family members",
    "Remain devoted through hardship",
    "Provide wise counsel when needed",
    "Preserve household unity after loss",
    "Maintain close maternal bonds",
    "Earn admiration for grace and conduct",
    "Avoid jealousy and rivalry",
    "Be remembered as a devoted matriarch",
    "Cultivate patience with loved ones",
    "Remain supportive during illness or hardship",
    "Preserve family honor across generations",
    "Keep peace between extended relatives",
    "Ensure children respect their elders",
    "Build relationships based on mutual duty",
    "Remain valued by friends and family",
    "Offer comfort during grief",
    "Avoid bitterness within marriage",
    "Maintain proper social boundaries",
    "Protect daughters from unsuitable matches",
    "Encourage unity during financial strain",
    "Keep family affairs discreet",
    "Be regarded as trustworthy and sincere",
    "Maintain lifelong companionship in marriage",
    "Support reconciliation after disputes",
    "Strengthen ties through hospitality and gatherings",
    "Remain attentive to loved ones’ needs",
    "Cultivate mutual understanding",
    "Avoid isolation from society",
    "Earn respect through consistent behavior",
    "Preserve closeness despite distance",
    "Build a dependable support network",
    "Protect vulnerable family members",
    "Encourage civility within the home",
    "Maintain loyalty among companions",
    "Provide stability during uncertain times",
    "Keep affection alive through routine life",
    "Remain patient with children and spouse",
    "Preserve meaningful friendships",
    "Avoid gossip and damaging rumors",
    "Encourage moral behavior in the household",
    "Support family prosperity through cooperation",
    "Remain graceful under social pressure",
    "Strengthen emotional bonds through shared duties",
    "Be valued for wisdom and reliability",
    "Maintain warm relations with married children",
    "Promote peace during inheritance disputes",
    "Remain compassionate toward others’ hardships",
    "Protect relationships from outside interference",
    "Preserve trust through honesty",
    "Ensure loved ones feel secure and supported",
    "Maintain lasting family unity",
    "Leave behind a legacy of devotion and care"
]
        relationship_goals_m = [
    "Secure a respectable marriage",
    "Provide stability for a family",
    "Earn the loyalty of a spouse",
    "Maintain authority within the household",
    "Protect the family’s reputation",
    "Build trust with loved ones",
    "Strengthen alliances through marriage",
    "Raise disciplined and capable children",
    "Maintain harmony in the home",
    "Be regarded as an honorable husband",
    "Earn the respect of relatives",
    "Support aging parents and kin",
    "Preserve family unity during hardship",
    "Ensure the family name is respected",
    "Maintain lifelong companionship in marriage",
    "Avoid scandal and public disgrace",
    "Provide guidance to younger family members",
    "Keep disputes under control",
    "Remain dependable in times of crisis",
    "Protect loved ones from hardship",
    "Maintain close ties with brothers and sisters",
    "Secure advantageous marriages for children",
    "Earn loyalty from servants or dependents",
    "Be trusted with family affairs",
    "Cultivate strong friendships",
    "Build reliable partnerships and alliances",
    "Maintain good standing in the community",
    "Support widowed or struggling relatives",
    "Be viewed as fair and just",
    "Preserve peace between generations",
    "Maintain influence within the family",
    "Encourage discipline and order at home",
    "Remain faithful to marital duties",
    "Strengthen bonds through shared labor",
    "Protect the household from outside threats",
    "Maintain respectful conduct in society",
    "Earn admiration for steady character",
    "Provide wise counsel during disputes",
    "Avoid estrangement from family",
    "Preserve affection despite hardship",
    "Ensure children honor family traditions",
    "Build lasting connections with neighbors",
    "Maintain civility during disagreements",
    "Be remembered as a strong patriarch",
    "Support the ambitions of family members",
    "Keep family matters private",
    "Protect the inheritance and legacy of the household",
    "Cultivate mutual respect with a spouse",
    "Remain composed under social pressure",
    "Encourage loyalty within the household",
    "Preserve bonds during long absences",
    "Maintain a dependable social circle",
    "Provide comfort during times of grief",
    "Remain attentive to family responsibilities",
    "Build relationships founded on duty and trust",
    "Avoid unnecessary rivalries",
    "Maintain influence among peers",
    "Protect children from harmful influences",
    "Encourage cooperation among relatives",
    "Maintain peace during financial hardship",
    "Earn praise for honorable conduct",
    "Strengthen ties through hospitality",
    "Remain respected by married children",
    "Support reconciliation after conflict",
    "Provide emotional steadiness during uncertainty",
    "Preserve the dignity of the household",
    "Remain patient during family difficulties",
    "Cultivate reliable business and social relationships",
    "Avoid damaging rumors or gossip",
    "Ensure fairness in inheritance matters",
    "Maintain strong paternal bonds",
    "Encourage moral behavior within the family",
    "Remain a source of security for loved ones",
    "Preserve close friendships over many years",
    "Be known for loyalty and dependability",
    "Strengthen bonds through shared traditions",
    "Protect vulnerable members of the household",
    "Maintain a calm and orderly home",
    "Build trust through consistency and honesty",
    "Remain supportive during illness and hardship",
    "Earn the confidence of influential families",
    "Promote unity among extended relatives",
    "Maintain meaningful correspondence with distant kin",
    "Provide opportunities for future generations",
    "Remain approachable despite authority",
    "Protect the family from public shame",
    "Encourage respect between siblings",
    "Maintain social dignity in all dealings",
    "Be regarded as a reliable friend and ally",
    "Strengthen family influence within the community",
    "Keep loyalty during political or social turmoil",
    "Remain emotionally controlled during disputes",
    "Provide stability after loss or tragedy",
    "Ensure family members feel protected and valued",
    "Promote cooperation over conflict",
    "Maintain lasting respect from peers and relatives",
    "Preserve family honor across generations",
    "Leave behind a legacy of loyalty and leadership",
    "Build enduring relationships based on mutual obligation",
    "Remain devoted to family responsibilities throughout life"
]

        x=randint(0,1)
        if x==1:
            career_goal=career_goals[randint(0,len(career_goals)-1)]
        else:
            career_goal=""
        x=randint(0,1)
        if x==1:
            if gender==f:
                health_goal=health_goals_w[randint(0,len(health_goals_w)-1)]
            else:
                health_goal=health_goals_m[randint(0,len(health_goals_m)-1)]
        else:
            health_goal=""
        x=randint(0,1)
        if x==1:
            if gender==f:
                relationship_goal=relationship_goals_w[randint(0,len(relationship_goals_w)-1)]
            else:
                relationship_goal=relationship_goals_m[randint(0,len(relationship_goals_m)-1)]
        else:
            relationship_goal=""
        character_code["Goals"]["Other"]=[career_goal,health_goal,relationship_goal]
        # Insecurities

        insecurities_f = [
    "Unworthy of marriage",
    "Plain compared to other women",
    "Unrefined in company",
    "Ignorant of polite manners",
    "Ill-equipped for social life",
    "Inadequate in conversation",
    "Too quiet to be noticed",
    "Too talkative to be admired",
    "Awkward in public gatherings",
    "Ashamed of poor education",
    "Embarrassed by weak handwriting",
    "Inferior because of limited accomplishments",
    "Behind other women in domestic skills",
    "Clumsy at needlework",
    "Poor at managing a household",
    "Incapable of pleasing elders",
    "Not graceful enough",
    "Not charming enough",
    "Not clever enough",
    "Not interesting enough",
    "Too ordinary",
    "Too dependent on family approval",
    "A burden in her own home",
    "Useless because she has no income",
    "Ashamed of not having a dowry",
    "Ashamed of having a small dowry",
    "Less desirable than her sisters",
    "Less accomplished than her cousins",
    "Less respected than married women",
    "Left behind by her peers",
    "Too old for courtship",
    "Too inexperienced for adulthood",
    "Socially invisible",
    "Unimportant in family decisions",
    "Powerless in her own affairs",
    "Embarrassed by her own opinions",
    "Her judgment is poor",
    "Her taste is unsophisticated",
    "Her dress is inferior",
    "Her clothing is too simple",
    "Ashamed of her station",
    "Out of place among wealthier families",
    "Out of place among educated people",
    "Too provincial",
    "Too common",
    "Not genteel enough",
    "Not modest enough",
    "Not dignified enough",
    "Not disciplined enough",
    "Not hardworking enough",
    "Not obedient enough",
    "Not patient enough",
    "Not practical enough",
    "Not dependable enough",
    "Not useful enough",
    "Not graceful in movement",
    "Self-conscious about her posture",
    "Self-conscious about her voice",
    "Self-conscious about her laugh",
    "Self-conscious about her accent",
    "Awkward in formal settings",
    "Foolish when corrected",
    "Childish among adults",
    "Too serious for company",
    "Too timid to matter",
    "Too sensitive to be admired",
    "Too emotional to be respected",
    "Too blunt to be liked",
    "Too reserved to be understood",
    "Too eager for attention",
    "Too easily overlooked",
    "Unable to keep a house in order",
    "Unable to supervise servants well",
    "Unable to handle money wisely",
    "Ashamed of household disorder",
    "Ashamed of imperfect housekeeping",
    "Ashamed of a lack of practical knowledge",
    "Ashamed of not knowing how to host properly",
    "Ashamed of poor table manners",
    "Ashamed of not knowing enough about religion",
    "Ashamed of not reading enough",
    "Ashamed of reading the wrong things",
    "Ashamed of being too dependent on others for guidance",
    "Ashamed of not speaking with confidence",
    "Ashamed of not having a pleasing manner",
    "Ashamed of not being admired",
    "Unchosen",
    "Unwanted",
    "Unappreciated",
    "Unprotected",
    "Unprepared for adult responsibilities",
    "Inferior in intellect",
    "Inferior in wit",
    "Inferior in beauty of character",
    "Inferior in domestic competence",
    "Inferior in poise",
    "Inferior in self-control",
    "Ashamed of her lack of influence",
    "Ashamed of not contributing enough",
    "Ashamed of not meeting family expectations",
    "Ashamed of not being a good daughter",
    "Ashamed of not being a good sister",
    "Ashamed of not being a good companion",
    "Ashamed of not being a good listener",
    "Ashamed of not being agreeable enough",
    "Ashamed of being easily flustered",
    "Ashamed of being unsure of herself",
    "Ashamed of being dependent on compliments",
    "Ashamed of not being more accomplished in music",
    "Ashamed of not being more accomplished in sewing",
    "Ashamed of not being more accomplished in drawing",
    "Ashamed of not being more accomplished in reading aloud",
    "Ashamed of not knowing proper social forms",
    "Ashamed of needing correction",
    "Ashamed of not being taken seriously",
    "Ashamed of seeming ungrateful",
    "Ashamed of seeming selfish",
    "Ashamed of seeming lazy",
    "Ashamed of seeming vain",
    "Ashamed of seeming awkward",
    "Ashamed of seeming simple-minded",
    "Ashamed of seeming too dependent",
    "Ashamed of seeming too proud",
    "Ashamed of seeming too plain",
    "Ashamed of seeming too weak",
    "Ashamed of not having enough polish",
    "Ashamed of not having enough composure",
    "Ashamed of not having enough restraint",
    "Ashamed of not having enough usefulness",
    "Ashamed of not having enough worth in the eyes of others",
    "Ashamed of not living up to the expectations of womanhood",
    "Ashamed of not being admired for her manners",
    "Ashamed of not being admired for her labor",
    "Ashamed of not being admired for her industry",
    "Ashamed of not being admired for her conduct",
    "Ashamed of not being admired for her modesty",
    "Ashamed of not being admired for her obedience",
    "Ashamed of not being admired for her household sense",
    "Ashamed of not being admired for her patience",
    "Ashamed of not being admired for her sobriety",
    "Ashamed of not being admired for her restraint",
    "Ashamed of not being seen as marriageable",
    "Ashamed of not being seen as suitable company",
    "Ashamed of not being seen as lady-like",
    "Ashamed of not being seen as accomplished",
    "Ashamed of not being seen as sensible",
    "Ashamed of not being seen as respectable",
    "Ashamed of not being seen as capable",
    "Ashamed of not being seen as worthy",
    "Ashamed of not being seen as admirable",
    "Ashamed of being compared unfavorably to others",
    "Ashamed of seeming inexperienced in life",
    "Ashamed of seeming naive",
    "Ashamed of seeming unsophisticated",
    "Ashamed of seeming unnecessary",
    "Ashamed of not measuring up to her own standards",
    "Ashamed of not meeting family standards",
    "Ashamed of not being a source of pride",
    "Ashamed of not having a settled future",
    "Ashamed of not being able to define her place",
    "Ashamed of needing reassurance",
    "Ashamed of not being self-possessed",
    "Ashamed of not being considered a fine match",
    "Ashamed of not being able to keep up appearances"
]
        insecurities_m = [
    'Not being trusted with responsibility at home',
    'Not being trusted with responsibility in trade',
    'Not being trusted with responsibility at temple',
    'Not being trusted with responsibility among peers',
    'Not being trusted with responsibility before elders',
    'Not being trusted with responsibility in courtship',
    'Not being trusted with responsibility with servants',
    'Not being trusted with responsibility in the household',
    'Not being trusted with responsibility in his apprenticeship',
    'Not being trusted with responsibility in business',
    'Not being trusted with responsibility in public life',
    'Not being trusted with responsibility in family matters',
    'Not being trusted with responsibility in times of hardship',
    'Not being trusted with responsibility when asked for advice',
    'Not being trusted with responsibility when money is short',
    'Not being trusted with responsibility when work is heavy',
    'Not being trusted with responsibility when speaking in company',
    'Not being trusted with responsibility when making promises',
    'Not being trusted with responsibility when decisions are urgent',
    'Not being trusted with responsibility when others depend on him',
    'Not knowing enough to make sound judgments at home',
    'Not knowing enough to make sound judgments in trade',
    'Not knowing enough to make sound judgments at temple',
    'Not knowing enough to make sound judgments among peers',
    'Not knowing enough to make sound judgments before elders',
    'Not knowing enough to make sound judgments in courtship',
    'Not knowing enough to make sound judgments with servants',
    'Not knowing enough to make sound judgments in the household',
    'Not knowing enough to make sound judgments in his apprenticeship',
    'Not knowing enough to make sound judgments in business',
    'Not knowing enough to make sound judgments in public life',
    'Not knowing enough to make sound judgments in family matters',
    'Not knowing enough to make sound judgments in times of hardship',
    'Not knowing enough to make sound judgments when asked for advice',
    'Not knowing enough to make sound judgments when money is short',
    'Not knowing enough to make sound judgments when work is heavy',
    'Not knowing enough to make sound judgments when speaking in company',
    'Not knowing enough to make sound judgments when making promises',
    'Not knowing enough to make sound judgments when decisions are urgent',
    'Not knowing enough to make sound judgments when others depend on him',
    'Not being respected by older men at home',
    'Not being respected by older men in trade',
    'Not being respected by older men at temple',
    'Not being respected by older men among peers',
    'Not being respected by older men before elders',
    'Not being respected by older men in courtship',
    'Not being respected by older men with servants',
    'Not being respected by older men in the household',
    'Not being respected by older men in his apprenticeship',
    'Not being respected by older men in business',
    'Not being respected by older men in public life',
    'Not being respected by older men in family matters',
    'Not being respected by older men in times of hardship',
    'Not being respected by older men when asked for advice',
    'Not being respected by older men when money is short',
    'Not being respected by older men when work is heavy',
    'Not being respected by older men when speaking in company',
    'Not being respected by older men when making promises',
    'Not being respected by older men when decisions are urgent',
    'Not being respected by older men when others depend on him',
    'Not living up to his father’s expectations at home',
    'Not living up to his father’s expectations in trade',
    'Not living up to his father’s expectations at temple',
    'Not living up to his father’s expectations among peers',
    'Not living up to his father’s expectations before elders',
    'Not living up to his father’s expectations in courtship',
    'Not living up to his father’s expectations with servants',
    'Not living up to his father’s expectations in the household',
    'Not living up to his father’s expectations in his apprenticeship',
    'Not living up to his father’s expectations in business',
    'Not living up to his father’s expectations in public life',
    'Not living up to his father’s expectations in family matters',
    'Not living up to his father’s expectations in times of hardship',
    'Not living up to his father’s expectations when asked for advice',
    'Not living up to his father’s expectations when money is short',
    'Not living up to his father’s expectations when work is heavy',
    'Not living up to his father’s expectations when speaking in company',
    'Not living up to his father’s expectations when making promises',
    'Not living up to his father’s expectations when decisions are urgent',
    'Not living up to his father’s expectations when others depend on him',
    'Not being able to support a household at home',
    'Not being able to support a household in trade',
    'Not being able to support a household at temple',
    'Not being able to support a household among peers',
    'Not being able to support a household before elders',
    'Not being able to support a household in courtship',
    'Not being able to support a household with servants',
    'Not being able to support a household in the household',
    'Not being able to support a household in his apprenticeship',
    'Not being able to support a household in business',
    'Not being able to support a household in public life',
    'Not being able to support a household in family matters',
    'Not being able to support a household in times of hardship',
    'Not being able to support a household when asked for advice',
    'Not being able to support a household when money is short',
    'Not being able to support a household when work is heavy',
    'Not being able to support a household when speaking in company',
    'Not being able to support a household when making promises',
    'Not being able to support a household when decisions are urgent',
    'Not being able to support a household when others depend on him',
    'Not having a clear place in the world at home',
    'Not having a clear place in the world in trade',
    'Not having a clear place in the world at temple',
    'Not having a clear place in the world among peers',
    'Not having a clear place in the world before elders',
    'Not having a clear place in the world in courtship',
    'Not having a clear place in the world with servants',
    'Not having a clear place in the world in the household',
    'Not having a clear place in the world in his apprenticeship',
    'Not having a clear place in the world in business',
    'Not having a clear place in the world in public life',
    'Not having a clear place in the world in family matters',
    'Not having a clear place in the world in times of hardship',
    'Not having a clear place in the world when asked for advice',
    'Not having a clear place in the world when money is short',
    'Not having a clear place in the world when work is heavy',
    'Not having a clear place in the world when speaking in company',
    'Not having a clear place in the world when making promises',
    'Not having a clear place in the world when decisions are urgent',
    'Not having a clear place in the world when others depend on him',
    'Being seen as useless at home',
    'Being seen as useless in trade',
    'Being seen as useless at temple',
    'Being seen as useless among peers',
    'Being seen as useless before elders',
    'Being seen as useless in courtship',
    'Being seen as useless with servants',
    'Being seen as useless in the household',
    'Being seen as useless in his apprenticeship',
    'Being seen as useless in business',
    'Being seen as useless in public life',
    'Being seen as useless in family matters',
    'Being seen as useless in times of hardship',
    'Being seen as useless when asked for advice',
    'Being seen as useless when money is short',
    'Being seen as useless when work is heavy',
    'Being seen as useless when speaking in company',
    'Being seen as useless when making promises',
    'Being seen as useless when decisions are urgent',
    'Being seen as useless when others depend on him',
    'Being seen as dependent at home',
    'Being seen as dependent in trade',
    'Being seen as dependent at temple',
    'Being seen as dependent among peers',
    'Being seen as dependent before elders',
    'Being seen as dependent in courtship',
    'Being seen as dependent with servants',
    'Being seen as dependent in the household',
    'Being seen as dependent in his apprenticeship',
    'Being seen as dependent in business',
    'Being seen as dependent in public life',
    'Being seen as dependent in family matters',
    'Being seen as dependent in times of hardship',
    'Being seen as dependent when asked for advice',
    'Being seen as dependent when money is short',
    'Being seen as dependent when work is heavy',
    'Being seen as dependent when speaking in company',
    'Being seen as dependent when making promises',
    'Being seen as dependent when decisions are urgent',
    'Being seen as dependent when others depend on him',
    'Being seen as unreliable at home',
    'Being seen as unreliable in trade',
    'Being seen as unreliable at temple',
    'Being seen as unreliable among peers',
    'Being seen as unreliable before elders',
    'Being seen as unreliable in courtship',
    'Being seen as unreliable with servants',
    'Being seen as unreliable in the household',
    'Being seen as unreliable in his apprenticeship',
    'Being seen as unreliable in business',
    'Being seen as unreliable in public life',
    'Being seen as unreliable in family matters',
    'Being seen as unreliable in times of hardship',
    'Being seen as unreliable when asked for advice',
    'Being seen as unreliable when money is short',
    'Being seen as unreliable when work is heavy',
    'Being seen as unreliable when speaking in company',
    'Being seen as unreliable when making promises',
    'Being seen as unreliable when decisions are urgent',
    'Being seen as unreliable when others depend on him',
    'Being seen as weak-willed at home',
    'Being seen as weak-willed in trade',
    'Being seen as weak-willed at temple',
    'Being seen as weak-willed among peers',
    'Being seen as weak-willed before elders',
    'Being seen as weak-willed in courtship',
    'Being seen as weak-willed with servants',
    'Being seen as weak-willed in the household',
    'Being seen as weak-willed in his apprenticeship',
    'Being seen as weak-willed in business',
    'Being seen as weak-willed in public life',
    'Being seen as weak-willed in family matters',
    'Being seen as weak-willed in times of hardship',
    'Being seen as weak-willed when asked for advice',
    'Being seen as weak-willed when money is short',
    'Being seen as weak-willed when work is heavy',
    'Being seen as weak-willed when speaking in company',
    'Being seen as weak-willed when making promises',
    'Being seen as weak-willed when decisions are urgent',
    'Being seen as weak-willed when others depend on him',
    'Being seen as cowardly at home',
    'Being seen as cowardly in trade',
    'Being seen as cowardly at temple',
    'Being seen as cowardly among peers',
    'Being seen as cowardly before elders',
    'Being seen as cowardly in courtship',
    'Being seen as cowardly with servants',
    'Being seen as cowardly in the household',
    'Being seen as cowardly in his apprenticeship',
    'Being seen as cowardly in business',
    'Being seen as cowardly in public life',
    'Being seen as cowardly in family matters',
    'Being seen as cowardly in times of hardship',
    'Being seen as cowardly when asked for advice',
    'Being seen as cowardly when money is short',
    'Being seen as cowardly when work is heavy',
    'Being seen as cowardly when speaking in company',
    'Being seen as cowardly when making promises',
    'Being seen as cowardly when decisions are urgent',
    'Being seen as cowardly when others depend on him',
    'Being seen as lazy at home',
    'Being seen as lazy in trade',
    'Being seen as lazy at temple',
    'Being seen as lazy among peers',
    'Being seen as lazy before elders',
    'Being seen as lazy in courtship',
    'Being seen as lazy with servants',
    'Being seen as lazy in the household',
    'Being seen as lazy in his apprenticeship',
    'Being seen as lazy in business',
    'Being seen as lazy in public life',
    'Being seen as lazy in family matters',
    'Being seen as lazy in times of hardship',
    'Being seen as lazy when asked for advice',
    'Being seen as lazy when money is short',
    'Being seen as lazy when work is heavy',
    'Being seen as lazy when speaking in company',
    'Being seen as lazy when making promises',
    'Being seen as lazy when decisions are urgent',
    'Being seen as lazy when others depend on him',
    'Being seen as reckless at home',
    'Being seen as reckless in trade',
    'Being seen as reckless at temple',
    'Being seen as reckless among peers',
    'Being seen as reckless before elders',
    'Being seen as reckless in courtship',
    'Being seen as reckless with servants',
    'Being seen as reckless in the household',
    'Being seen as reckless in his apprenticeship',
    'Being seen as reckless in business',
    'Being seen as reckless in public life',
    'Being seen as reckless in family matters',
    'Being seen as reckless in times of hardship',
    'Being seen as reckless when asked for advice',
    'Being seen as reckless when money is short',
    'Being seen as reckless when work is heavy',
    'Being seen as reckless when speaking in company',
    'Being seen as reckless when making promises',
    'Being seen as reckless when decisions are urgent',
    'Being seen as reckless when others depend on him',
    'Being seen as foolish at home',
    'Being seen as foolish in trade',
    'Being seen as foolish at temple',
    'Being seen as foolish among peers',
    'Being seen as foolish before elders',
    'Being seen as foolish in courtship',
    'Being seen as foolish with servants',
    'Being seen as foolish in the household',
    'Being seen as foolish in his apprenticeship',
    'Being seen as foolish in business',
    'Being seen as foolish in public life',
    'Being seen as foolish in family matters',
    'Being seen as foolish in times of hardship',
    'Being seen as foolish when asked for advice',
    'Being seen as foolish when money is short',
    'Being seen as foolish when work is heavy',
    'Being seen as foolish when speaking in company',
    'Being seen as foolish when making promises',
    'Being seen as foolish when decisions are urgent',
    'Being seen as foolish when others depend on him',
    'Being seen as childish at home',
    'Being seen as childish in trade',
    'Being seen as childish at temple',
    'Being seen as childish among peers',
    'Being seen as childish before elders',
    'Being seen as childish in courtship',
    'Being seen as childish with servants',
    'Being seen as childish in the household',
    'Being seen as childish in his apprenticeship',
    'Being seen as childish in business',
    'Being seen as childish in public life',
    'Being seen as childish in family matters',
    'Being seen as childish in times of hardship',
    'Being seen as childish when asked for advice',
    'Being seen as childish when money is short',
    'Being seen as childish when work is heavy',
    'Being seen as childish when speaking in company',
    'Being seen as childish when making promises',
    'Being seen as childish when decisions are urgent',
    'Being seen as childish when others depend on him',
    'Being seen as selfish at home',
    'Being seen as selfish in trade',
    'Being seen as selfish at temple',
    'Being seen as selfish among peers',
    'Being seen as selfish before elders',
    'Being seen as selfish in courtship',
    'Being seen as selfish with servants',
    'Being seen as selfish in the household',
    'Being seen as selfish in his apprenticeship',
    'Being seen as selfish in business',
    'Being seen as selfish in public life',
    'Being seen as selfish in family matters',
    'Being seen as selfish in times of hardship',
    'Being seen as selfish when asked for advice',
    'Being seen as selfish when money is short',
    'Being seen as selfish when work is heavy',
    'Being seen as selfish when speaking in company',
    'Being seen as selfish when making promises',
    'Being seen as selfish when decisions are urgent',
    'Being seen as selfish when others depend on him',
    'Being seen as dishonorable at home',
    'Being seen as dishonorable in trade',
    'Being seen as dishonorable at temple',
    'Being seen as dishonorable among peers',
    'Being seen as dishonorable before elders',
    'Being seen as dishonorable in courtship',
    'Being seen as dishonorable with servants',
    'Being seen as dishonorable in the household',
    'Being seen as dishonorable in his apprenticeship',
    'Being seen as dishonorable in business',
    'Being seen as dishonorable in public life',
    'Being seen as dishonorable in family matters',
    'Being seen as dishonorable in times of hardship',
    'Being seen as dishonorable when asked for advice',
    'Being seen as dishonorable when money is short',
    'Being seen as dishonorable when work is heavy',
    'Being seen as dishonorable when speaking in company',
    'Being seen as dishonorable when making promises',
    'Being seen as dishonorable when decisions are urgent',
    'Being seen as dishonorable when others depend on him',
    'Being seen as ungrateful at home',
    'Being seen as ungrateful in trade',
    'Being seen as ungrateful at temple',
    'Being seen as ungrateful among peers',
    'Being seen as ungrateful before elders',
    'Being seen as ungrateful in courtship',
    'Being seen as ungrateful with servants',
    'Being seen as ungrateful in the household',
    'Being seen as ungrateful in his apprenticeship',
    'Being seen as ungrateful in business',
    'Being seen as ungrateful in public life',
    'Being seen as ungrateful in family matters',
    'Being seen as ungrateful in times of hardship',
    'Being seen as ungrateful when asked for advice',
    'Being seen as ungrateful when money is short',
    'Being seen as ungrateful when work is heavy',
    'Being seen as ungrateful when speaking in company',
    'Being seen as ungrateful when making promises',
    'Being seen as ungrateful when decisions are urgent',
    'Being seen as ungrateful when others depend on him',
    'Being seen as disloyal at home',
    'Being seen as disloyal in trade',
    'Being seen as disloyal at temple',
    'Being seen as disloyal among peers',
    'Being seen as disloyal before elders',
    'Being seen as disloyal in courtship',
    'Being seen as disloyal with servants',
    'Being seen as disloyal in the household',
    'Being seen as disloyal in his apprenticeship',
    'Being seen as disloyal in business',
    'Being seen as disloyal in public life',
    'Being seen as disloyal in family matters',
    'Being seen as disloyal in times of hardship',
    'Being seen as disloyal when asked for advice',
    'Being seen as disloyal when money is short',
    'Being seen as disloyal when work is heavy',
    'Being seen as disloyal when speaking in company',
    'Being seen as disloyal when making promises',
    'Being seen as disloyal when decisions are urgent',
    'Being seen as disloyal when others depend on him',
    'Being seen as unmanly at home',
    'Being seen as unmanly in trade',
    'Being seen as unmanly at temple',
    'Being seen as unmanly among peers',
    'Being seen as unmanly before elders',
    'Being seen as unmanly in courtship',
    'Being seen as unmanly with servants',
    'Being seen as unmanly in the household',
    'Being seen as unmanly in his apprenticeship',
    'Being seen as unmanly in business',
    'Being seen as unmanly in public life',
    'Being seen as unmanly in family matters',
    'Being seen as unmanly in times of hardship',
    'Being seen as unmanly when asked for advice',
    'Being seen as unmanly when money is short',
    'Being seen as unmanly when work is heavy',
    'Being seen as unmanly when speaking in company',
    'Being seen as unmanly when making promises',
    'Being seen as unmanly when decisions are urgent',
    'Being seen as unmanly when others depend on him',
    'Failing to inherit his father’s trade',
    'Failing to master his craft',
    'Failing to learn the trade quickly enough',
    'Failing to keep his accounts straight',
    'Failing to save enough for the future',
    'Failing to provide for dependents',
    'Failing to win the confidence of patrons',
    'Failing to keep a promise under pressure',
    'Failing to speak with authority',
    'Failing to control his temper',
    'Failing to protect his family’s name',
    'Failing to settle disputes fairly',
    'Failing to lead others well',
    'Failing to keep pace with competitors',
    'Failing to read or write as well as expected',
    'Failing to understand legal matters',
    'Failing to avoid debt',
    'Failing to make himself useful',
    'Failing to impress employers',
    'Failing to rise above poverty',
    'Failing to manage a workshop properly',
    'Failing to supervise apprentices',
    'Failing to handle responsibilities without help',
    'Failing to keep his household orderly',
    'Failing to measure up to civic duty',
    'Failing to be worthy of marriage',
    'Failing to earn a wife’s trust',
    'Failing to secure a respectable match',
    'Failing to court with proper decorum',
    'Failing to provide a stable future for children',
    'Failing to maintain sobriety when expected',
    'Failing to resist vice',
    'Failing to keep company with respectable men',
    'Failing to be disciplined in prayer',
    'Failing to deserve his station',
    'Failing to act with courage when required',
    'Failing to defend his opinions',
    'Failing to speak convincingly before others',
    'Failing to manage his reputation',
    'Failing to endure long labor',
    'Failing to keep his word in business',
    'Failing to control gambling habits',
    'Failing to avoid wasting time',
    'Failing to distinguish himself in the militia',
    'Failing to earn favor from superiors',
    'Failing to make his family proud',
    'Failing to be considered marriage material',
    'Failing to establish independence',
    'Failing to live up to his obligations',
    'Failing to command respect in his own home',
    'Failing to provide useful guidance to younger men',
    'Failing to contribute to the parish',
    'Failing to remain steady under criticism',
    'Failing to learn from mistakes',
    'Failing to avoid public embarrassment',
    'Failing to keep his affairs private',
    'Failing to avoid scandal',
    'Failing to preserve family property',
    'Failing to be taken seriously in negotiations',
    'Failing to prove himself in competition',
    'Failing to secure work consistently',
    'Failing to keep his household fed',
    'Failing to build lasting alliances',
    'Failing to navigate social rank correctly',
    'Failing to meet expectations of manhood',
    'Failing to gain the respect of women',
    'Failing to gain the respect of children',
    'Failing to hold his own in debate',
    'Failing to appear competent to strangers',
    'Failing to carry himself with proper bearing',
    'Failing to control spending',
    'Failing to protect his own future',
    'Failing to be remembered well',
    'Failing to leave a useful legacy',
    'Failing to preserve family honor',
    'Failing to become a man others can rely on',
    'Failing to maintain order under pressure',
    'Failing to keep his word to kin',
    'Failing to be useful in crisis',
    'Failing to prove his worth after youth',
    'Failing to turn opportunity into security',
    'Failing to keep himself occupied productively',
    'Failing to meet the expectations of his station',
    'Failing to act honorably when tempted',
    'Failing to distinguish duty from convenience',
    'Failing to show proper restraint',
    'Failing to act decisively',
    'Failing to defend his household',
    'Failing to be a good son',
    'Failing to be a good husband',
    'Failing to be a good father',
    'Failing to be a good brother',
    'Failing to be a good master',
    'Failing to be a good apprentice',
    'Failing to be a good soldier',
    'Failing to be a good citizen',
    'Failing to be a good Christian',
    'Failing to be a dependable friend',
    'Failing to keep his honor intact',
    'Failing to become self-sufficient',
    'Failing to escape debt and dependence',
]
        body_ins_m = [
    "Being too short for a grown man",
    "Being too tall to move gracefully",
    "Looking too slight beside other men",
    "Looking too broad and ungainly",
    "Looking stooped from poor posture",
    "Looking stiff and unnatural when standing",
    "Having narrow shoulders",
    "Having sloping shoulders",
    "Having uneven shoulders",
    "Having a chest that looks too flat",
    "Having a chest that looks too thin",
    "Having a chest that looks too sunken",
    "Having a waist that seems too narrow",
    "Having a waist that seems too thick",
    "Having hips that look awkward in cut",
    "Having legs that seem too thin",
    "Having legs that seem too heavy",
    "Having calves that appear weak",
    "Having ankles that appear frail",
    "Having knees that look knobby",
    "Having feet that look too large",
    "Having feet that look too small",
    "Walking with an awkward gait",
    "Standing with a slight hunch",
    "Standing with a sway that looks uncertain",
    "Carrying himself with no natural ease",
    "Appearing clumsy in his movements",
    "Appearing awkward when turning or bowing",
    "Appearing ungainly when climbing stairs",
    "Looking like he lacks physical vigor",
    "Looking like he tires easily",
    "Looking underfed and spare",
    "Looking too lean to be robust",
    "Looking soft and without firmness",
    "Looking heavy and cumbersome",
    "Looking unbalanced from head to toe",
    "Looking as though his body is not well proportioned",
    "Having arms that seem too thin",
    "Having arms that seem too short",
    "Having hands that look too small",
    "Having hands that look rough and awkward",
    "Having fingers that look clumsy",
    "Having wrists that appear weak",
    "Having a neck that looks too long",
    "Having a neck that looks too short",
    "Having a head that seems too large for his frame",
    "Having a head that seems too small for his body",
    "Having a face that looks long and severe",
    "Having a face that looks narrow and weak",
    "Having a face that looks too round and soft",
    "Having a jaw that appears weak",
    "Having a jaw that appears uneven",
    "Having a chin that seems too small",
    "Having a chin that seems too prominent",
    "Having cheeks that look hollow",
    "Having cheeks that look too full",
    "Having a nose that seems awkwardly shaped",
    "Having a nose that looks too large",
    "Having a nose that looks too small",
    "Having a nose that looks crooked",
    "Having eyes that seem too close together",
    "Having eyes that seem too far apart",
    "Having eyes that look dull",
    "Having eyes that look tired",
    "Having a stare that feels unsettling",
    "Having a gaze that seems timid",
    "Having a gaze that seems vacant",
    "Having eyebrows that look uneven",
    "Having a brow that appears heavy",
    "Having a brow that appears too bare",
    "Having a forehead that looks too broad",
    "Having a forehead that looks too narrow",
    "Having ears that seem too large",
    "Having ears that stick out too much",
    "Having a mouth that looks ungainly",
    "Having lips that look too thin",
    "Having lips that look too thick",
    "Having a smile that seems awkward",
    "Having teeth that look uneven",
    "Having teeth that look stained",
    "Having teeth that look sparse",
    "Having a jaw that seems weak when speaking",
    "Having a face that reddens too easily",
    "Having a face that pales too easily",
    "Having skin that looks rough and weathered",
    "Having skin that looks blotchy",
    "Having skin that looks pitted",
    "Having skin that looks scarred by old illness",
    "Having skin that looks too pale",
    "Having skin that looks too sallow",
    "Having skin that looks overly flushed",
    "Having skin that looks sunburnt and coarse",
    "Having skin that looks greasy",
    "Having skin that looks dry and cracked",
    "Having a complexion that seems unhealthy",
    "Having a complexion that seems unwholesome",
    "Having freckles that he dislikes",
    "Having blemishes that draw the eye",
    "Having pimples that mar his face",
    "Having marks of old boils",
    "Having a face that looks constantly weary",
    "Having a face that looks prematurely aged",
    "Having dark circles under the eyes",
    "Having hollow temples",
    "Having a thin and colorless look",
    "Having a thick neck that seems ungainly",
    "Having a throat that looks too exposed",
    "Having a voice that draws attention to his looks",
    "Having a beard that grows patchy",
    "Having sideburns that do not sit well",
    "Having whiskers that make him look unkempt",
    "Having a mustache that looks thin and awkward",
    "Having hair that is too sparse on top",
    "Having a receding hairline",
    "Having a bald patch that is easy to notice",
    "Having hair that looks too fine",
    "Having hair that looks too coarse",
    "Having hair that is difficult to keep neat",
    "Having hair that parts badly",
    "Having hair that refuses to lie flat",
    "Having hair that looks greasy by noon",
    "Having hair that looks powdered unevenly",
    "Having hair that seems too plain",
    "Having hair that seems too wild",
    "Having hair that lacks proper curl or shape",
    "Having a wig that sits badly",
    "Having a wig that looks obvious",
    "Having a wig that is worn too long",
    "Having a wig that looks cheap",
    "Having an untidy hairline",
    "Having a barbered style that does not suit him",
    "Having eyebrows that need trimming but are not",
    "Having facial hair that grows patchily",
    "Having a neckcloth that sits awkwardly",
    "Having a collar that makes his neck look short",
    "Having a coat that hangs poorly on him",
    "Having sleeves that make his arms look thin",
    "Having cuffs that emphasize his wrists",
    "Having stockings that reveal thin legs",
    "Having stockings that bunch at the ankle",
    "Having shoes that make his feet look awkward",
    "Having buckles that seem too ornate for him",
    "Having clothes that sit crookedly on his body",
    "Having buttons that pull across his chest",
    "Having seams that expose an uneven fit",
    "Having garments that make him look younger than he is",
    "Having garments that make him look older than he is",
    "Having clothes that seem too shabby for his age",
    "Having clothes that seem too rich for his station",
    "Having clothes that appear worn at the elbows",
    "Having clothes that appear patched in plain sight",
    "Having sleeves that are too short",
    "Having cuffs that are frayed",
    "Having a waistcoat that lies badly",
    "Having breeches that show wear in awkward places",
    "Having stockings that sag",
    "Having stockings that wrinkle at the ankle",
    "Having a cravat tied badly",
    "Having a cravat that looks stiff and uncomfortable",
    "Having a hat that sits too high on his head",
    "Having a hat that sits too low on his brow",
    "Having a hat that makes him look smaller",
    "Having a hat that makes him look foolish",
    "Having a coat that makes his shoulders look narrow",
    "Having a coat that makes his frame look boxy",
    "Having a coat that makes him seem swaddled",
    "Having polished shoes that still look ungainly on him",
    "Having shoes that reveal the shape of his feet too much",
    "Having knees that look prominent in tight breeches",
    "Having elbows that appear knotty through cloth",
    "Having knuckles that look rough and battered",
    "Having fingers that look stained by work",
    "Having nails that look ragged",
    "Having hands that appear calloused and ungentle",
    "Having hands that look too delicate for a man",
    "Having a neck that shows strain or tension",
    "Having a jawline softened by poor living",
    "Having a face that looks perpetually grim",
    "Having a face that looks foolish when he smiles",
    "Having a smile that exposes crooked teeth",
    "Having a mouth that looks severe when closed",
    "Having a brow that seems permanently furrowed",
    "Having a look that appears nervous and weak",
    "Having a look that appears smug and unattractive",
    "Having a look that appears empty",
    "Having a look that appears self-important",
    "Having a profile that looks awkward from the side",
    "Having a profile that seems imbalanced",
    "Having an upper lip that appears too thin",
    "Having an upper lip that appears too weak",
    "Having a lower lip that seems too full",
    "Having a nose bridge that draws attention",
    "Having nostrils that seem too wide",
    "Having a chin that retreats too far back",
    "Having a chin that juts too strongly",
    "Having cheeks that sag slightly",
    "Having cheeks that look pinched",
    "Having temples that look sunken",
    "Having a brow that seems low and heavy",
    "Having a brow that seems too smooth and boyish",
    "Having a face that lacks masculine hardness in his eyes",
    "Having a face that lacks a steady expression",
    "Having a complexion that makes him look sickly",
    "Having a complexion that makes him look unfit",
    "Having a complexion that makes him look weak",
    "Having a complexion that makes him look dull",
    "Having skin that looks damp and clammy",
    "Having skin that looks rough from the weather",
    "Having a neck that appears too thin to hold his head well",
    "Having a neck that appears too thick to look elegant",
    "Having a body that seems all angles and no strength",
    "Having a body that seems thick in the wrong places",
    "Having a body that seems narrow through the torso",
    "Having a body that seems wide in the middle",
    "Having a back that looks too curved",
    "Having a back that looks too straight and stiff",
    "Having a spine that seems obvious through his clothes",
    "Having a chest that collapses inward",
    "Having a chest that sticks out awkwardly",
    "Having shoulders that slope too much in his coat",
    "Having shoulders that look rigid and square",
    "Having arms that appear too short for labor",
    "Having arms that appear too long and awkward",
    "Having forearms that look thin under sleeves",
    "Having forearms that look coarse and veined",
    "Having a stomach that looks too soft",
    "Having a stomach that seems to jut forward",
    "Having a stomach that looks sunken and weak",
    "Having a stance that seems unsteady",
    "Having a walk that seems stiff and unnatural",
    "Having a walk that seems dragging and slow",
    "Having a walk that seems too hurried and awkward",
    "Having a manner of standing that draws attention",
    "Having a manner of sitting that looks ill-bred",
    "Having a manner of bowing that looks clumsy",
    "Having a manner of removing his hat that looks inept",
    "Having a manner of dressing that looks careless",
    "Having a manner of dressing that looks overdone",
    "Having a collar that does not frame his face well",
    "Having a neckcloth knot that looks lopsided",
    "Having a waistcoat that seems ill-chosen",
    "Having breeches that seem too tight in front",
    "Having breeches that seem too loose in the seat",
    "Having stockings that make his legs look spindly",
    "Having stockings that make his legs look bulky",
    "Having shoes that make his step look heavy",
    "Having shoes that seem untidy at the heel",
    "Having a hat brim that shadows his face badly",
    "Having powdered hair that makes him look older",
    "Having powdered hair that makes him look fussy",
    "Having a wig that makes him seem artificial",
    "Having a wig that makes him seem vain",
    "Having a wig that slips when he moves",
    "Having a wig that does not match his face",
    "Having side curls that appear contrived",
    "Having hair tied back in a way that exposes too much forehead",
    "Having hair tied back in a way that exposes a weak jaw",
    "Having a face that photographs would not flatter",
    "Having a face that appears plain in every angle",
    "Having a face that looks more boyish than manly",
    "Having a face that looks more stern than handsome",
    "Having a face that looks more tired than healthy",
    "Having a face that looks more rustic than polished",
    "Having a face that looks too rough for polite rooms",
    "Having a face that looks too smooth for serious men",
    "Having a chin that makes him seem uncertain",
    "Having a mouth that seems too small for authority",
    "Having a mouth that seems too wide when speaking",
    "Having a nose that dominates his features",
    "Having ears that frame his head badly",
    "Having eyes that make him look sleepy",
    "Having eyes that make him look distracted",
    "Having eyes that make him look suspicious",
    "Having eyes that make him look weak-willed",
    "Having cheeks that sink too sharply",
    "Having cheeks that swell too easily",
    "Having hands that betray his age",
    "Having hands that look unsteady",
    "Having hands that seem too soft",
    "Having hands that seem too battered",
    "Having fingernails that are never quite clean enough",
    "Having nails that look bitten or torn",
    "Having knuckles that look scarred and worn",
    "Having wrists that seem too fragile",
    "Having wrists that look too thick under cuffs",
    "Having an ankle that looks crooked",
    "Having a foot that turns in awkwardly",
    "Having a foot that turns out awkwardly",
    "Having one leg that looks shorter than the other",
    "Having a limp that changes the look of his whole frame",
    "Having a scar that cannot be hidden",
    "Having a scar that draws the eye first",
    "Having a mark of old smallpox on his face",
    "Having pitted skin from illness",
    "Having a burn mark on his hand",
    "Having a cut mark across his brow",
    "Having a torn ear from some old mishap",
    "Having a broken nose that never set straight",
    "Having an eye that looks damaged or clouded",
    "Having a crooked tooth that shows when he speaks",
    "Having missing teeth that spoil his look",
    "Having a mouth that seems badly damaged from work or injury",
    "Having a face that carries the look of too much hardship",
    "Having a body that shows signs of hunger",
    "Having a body that shows signs of poor nourishment",
    "Having a body that seems worn down before its time",
    "Having a body that seems older than his years",
    "Having a body that seems weak beside more robust men",
    "Having a body that seems unable to fill his clothes properly",
    "Having a body that seems overfilled by his clothes",
    "Having a body that appears awkward from behind",
    "Having a body that appears awkward from the front",
    "Having a body that appears awkward from the side",
    "Having a body that looks ungainly on horseback",
    "Having a body that looks clumsy in the saddle",
    "Having a body that looks poor when walking into a room",
    "Having a body that looks poor when kneeling in temple",
    "Having a body that looks poor when standing for long",
    "Having a body that looks poor when dancing",
    "Having a body that looks poor when leaning on a table",
    "Having a body that looks poor when lifting his hat",
    "Having a body that looks poor when fastening his coat",
    "Having a body that looks poor when reaching overhead",
    "Having a body that looks poor when taking a bow",
    "Having a face that seems too stern to be liked",
    "Having a face that seems too soft to be respected",
    "Having a face that seems too blank to be interesting",
    "Having a face that seems too expressive to be dignified",
    "Having a face that seems too flushed after exertion",
    "Having a face that seems too pale indoors",
    "Having a face that seems too tanned and rough",
    "Having a face that seems too weather-beaten",
    "Having a face that seems too young for his responsibilities",
    "Having a face that seems too old for his duties",
    "Having a neck that shows the strain of hard work",
    "Having a throat that looks too thin",
    "Having a throat that looks too exposed when dressed formally",
    "Having shoulders that never seem to sit right in coats",
    "Having a collar that exposes the awkward line of his neck",
    "Having a waistline that looks soft under formal wear",
    "Having a silhouette that seems ungentlemanly",
    "Having a silhouette that seems too sharp and awkward",
    "Having a silhouette that seems too slight for his role",
    "Having a silhouette that seems too bulky for elegance",
    "Having a silhouette that seems unimpressive from afar",
    "Having a silhouette that loses shape in bright light",
    "Having a silhouette that looks like a boy’s, not a man’s",
    "Having a silhouette that looks like a laborer’s, not a gentleman’s",
    "Having a silhouette that looks too dressed up for his build",
    "Having a silhouette that looks too poorly filled out by his clothes",
    "Having a countenance that appears perpetually unsure",
    "Having a countenance that appears perpetually tired",
    "Having a countenance that appears perpetually stern",
    "Having a countenance that appears perpetually nervous",
    "Having a countenance that appears perpetually distracted",
    "Having a countenance that appears perpetually crude",
    "Having a countenance that appears perpetually plain",
    "Having a countenance that appears perpetually strained",
    "Having a countenance that appears perpetually boyish",
    "Having a countenance that appears perpetually aged",
    "Having a body that does not suit fine dress",
    "Having a body that does not suit work clothes either",
    "Having a body that makes every coat sit badly",
    "Having a body that makes every hat look wrong",
    "Having a body that makes every pair of breeches noticeable",
    "Having a body that makes him feel smaller than he is",
    "Having a body that makes him feel larger than he is",
    "Having a body that seems built for neither grace nor labor",
    "Having a body that seems built for neither parade nor work",
    "Having a body that seems out of proportion in any attire",
    "Having a face that is easy to remember for the wrong reasons",
    "Having a face that is easy to mock",
    "Having a face that is hard to make handsome",
    "Having a face that looks severe even when he tries to smile",
    "Having a face that looks foolish in candlelight",
    "Having a face that looks worse in daylight",
    "Having a face that looks unfinished",
    "Having a face that looks weathered before its time",
    "Having a face that seems to carry every worry visibly",
    "Having a face that never seems to look rested",
    "Having hair that is thin at the crown",
    "Having hair that is thin at the temples",
    "Having hair that is too oily to appear neat for long",
    "Having hair that is too dry and lifeless",
    "Having hair that refuses to hold shape",
    "Having hair that seems lifeless under powder",
    "Having hair that appears too neglected",
    "Having hair that appears too carefully arranged",
    "Having a beard that is impossible to tame",
    "Having a beard that grows unevenly on his cheeks",
    "Having a beard that makes him look older than he wants",
    "Having a beard that makes him look younger than he wants",
    "Having a mustache that looks weak and patchy",
    "Having whiskers that are never quite respectable",
    "Having a chin that looks barren and bare",
    "Having a face that seems unfinished without facial hair",
    "Having facial hair that seems too coarse",
    "Having facial hair that seems too thin",
    "Having a powdering routine that still leaves him looking off",
    "Having a barbered appearance that never seems polished enough",
    "Having a style that looks borrowed from another man",
    "Having a style that looks outdated",
    "Having a style that looks too theatrical",
    "Having a style that looks too plain to matter",
    "Having a style that looks mismatched",
    "Having a style that makes him seem vain",
    "Having a style that makes him seem careless",
    "Having a style that makes him seem provincial",
    "Having a style that makes him seem affected",
    "Having a style that makes him seem inferior to gentlemen of rank",
    "Having a body that shows every sign of strain from labor",
    "Having a body that shows every sign of age before its time",
    "Having a body that shows every sign of poor sleep",
    "Having a body that shows every sign of poor living",
    "Having a body that shows every sign of lack of training",
    "Having a body that looks uncertain in a mirror",
    "Having a body that looks awkward in formal portraiture",
    "Having a body that looks awkward in public assemblies",
    "Having a body that looks awkward during introductions",
    "Having a body that looks awkward when seated beside others",
    "Having a face that cannot hide embarrassment well",
    "Having a face that flushes too obviously",
    "Having a face that pales too obviously",
    "Having a face that gives away every discomfort",
    "Having a face that does not look steady under scrutiny",
    "Having a face that looks strained in company",
    "Having a face that looks ill at ease in good clothes",
    "Having a face that looks out of place in a polished room",
    "Having a face that seems too rough for refinement",
    "Having a face that seems too plain for admiration",
    "Having a face that seems too irregular to be called handsome",
    "Having a neckcloth that makes his chin look weak",
    "Having a coat that emphasizes his narrow chest",
    "Having a coat that emphasizes his rounded middle",
    "Having breeches that make his legs appear awkwardly shaped",
    "Having stockings that reveal every flaw in his calves",
    "Having shoes that make his stance look clumsy",
    "Having a hat that throws his features off balance",
    "Having a wig that sits as though borrowed",
    "Having a collar that frames his face badly",
    "Having cuffs that make his wrists seem frail",
    "Having buttons that draw attention to his uneven fit",
    "Having a silhouette that lacks distinction",
    "Having a silhouette that seems forgettable",
    "Having a face that is not suited to admiration",
    "Having a face that does not photograph well in memory",
    "Having a frame that seems unmanly by the standards of his day",
    "Having a frame that seems less impressive than his peers",
    "Having a frame that seems too worn for youth",
    "Having a frame that seems too juvenile for adulthood",
    "Having a look that never quite inspires confidence",
    "Having a look that seems shabby even when clean",
    "Having a look that seems overly stiff when dressed up",
    "Having a look that seems too coarse for polite company",
    "Having a look that seems too fragile for respect",
    "Having a look that seems too hard for warmth",
    "Having a look that seems too empty for charm",
    "Having a look that seems too severe for ease",
    "Having a look that seems too weak for admiration",
    "Having a look that seems too old for his years",
    "Having a look that seems too boyish for his rank",
    "Having a face with no clear feature to be praised",
    "Having a body that is difficult to present well",
    "Having a body that never seems to carry clothes well",
    "Having a body that draws unwanted notice in any room",
    "Having a body that seems to betray him under pressure",
    "Having a body that seems to shrink in formal settings",
    "Having a body that seems to loom in awkward ways",
    "Having a body that seems to fold in on itself",
    "Having a body that seems uncommonly ungainly",
    "Having a body that seems plain where others seem distinguished",
    "Having a body that seems ill suited to being looked at",
    "Having a face that seems ordinary in the worst way",
    "Having a face that seems memorable only for flaws",
    "Having a face that seems marred by every hardship",
    "Having a face that seems marked by too much labor",
    "Having a face that seems marked by too much worry",
    "Having a face that seems marked by too many winters",
    "Having a face that seems marked by neglect",
    "Having a face that seems marked by lack of care",
    "Having a face that seems marked by rough living",
    "Having a face that seems marked by poor breeding",
    "Having a body that seems to announce his station too plainly",
    "Having a body that seems to hide his station badly",
    "Having a body that seems unsuited to public respect",
    "Having a body that seems unsuited to polite admiration",
    "Having a body that seems unsuited to courtship",
    "Having a body that seems unsuited to authority",
    "Having a body that seems unsuited to confidence",
    "Having a body that seems unsuited to display",
    "Having a body that seems unsuited to portraiture",
    "Having a body that seems unsuited to ordinary clothes",
    "Having a body that seems unsuited to fine clothes",
    "Having a face that seems to age the moment he is criticized",
    "Having a face that seems to reveal every insult",
    "Having a face that seems to show every injury",
    "Having a face that seems to wear his burdens openly",
    "Having a face that seems to wear his poverty openly",
    "Having a face that seems to wear his fatigue openly",
    "Having a face that seems to wear his shame openly",
]
        body_ins_f = [
    'Ashamed of a long face',
    'Ashamed of a round face',
    'Ashamed of a broad face',
    'Ashamed of a narrow face',
    'Ashamed of a sharp face',
    'Ashamed of a thin face',
    'Ashamed of a full face',
    'Ashamed of a gaunt face',
    'Ashamed of a soft face',
    'Ashamed of a severe face',
    'Ashamed of a plain face',
    'Ashamed of a tired face',
    'Ashamed of a sunken face',
    'Ashamed of a puffy face',
    'Ashamed of a pinched face',
    'Ashamed of a stern face',
    'Ashamed of an uneven face',
    'Ashamed of a youthful face',
    'Ashamed of an old-looking face',
    'Ashamed of a colorless face',
    'Ashamed of a freckled face',
    'Ashamed of a blotchy face',
    'Ashamed of a scarred face',
    'Ashamed of a pitted face',
    'Ashamed of a weathered face',
    'Ashamed of a dull face',
    'Ashamed of a heavy face',
    'Ashamed of a delicate face',
    'Ashamed of a rough face',
    'Ashamed of an angular face',
    'Ashamed of a flushed face',
    'Ashamed of a pale face',
    'Ashamed of a sallow face',
    'Ashamed of a ruddy face',
    'Ashamed of a waxy face',
    'Ashamed of a mottled face',
    'Ashamed of a marked face',
    'Ashamed of a lopsided face',
    'Ashamed of a weak face',
    'Ashamed of a harsh face',
    'Ashamed of a small face',
    'Ashamed of a large face',
    'Ashamed of a coarsened face',
    'Ashamed of a fragile face',
    'Ashamed of a weary face',
    'Ashamed of a shadowed face',
    'Ashamed of a strained face',
    'Ashamed of a nervous face',
    'Ashamed of a stiff face',
    'Ashamed of an ordinary face',
    'Embarrassed by a high forehead',
    'Embarrassed by a low forehead',
    'Embarrassed by a broad forehead',
    'Embarrassed by a narrow forehead',
    'Embarrassed by a wrinkled forehead',
    'Embarrassed by a smooth forehead',
    'Embarrassed by a furrowed forehead',
    'Embarrassed by a marked forehead',
    'Embarrassed by a heavy brow',
    'Embarrassed by a weak brow',
    'Embarrassed by a thick brow',
    'Embarrassed by a thin brow',
    'Embarrassed by uneven brows',
    'Embarrassed by overgrown brows',
    'Embarrassed by sparce brows',
    'Embarrassed by arched brows',
    'Embarrassed by stern brows',
    'Embarrassed by drooping brows',
    'Embarrassed by crooked brows',
    'Embarrassed by asymmetrical brows',
    'Embarrassed by a prominent brow',
    'Embarrassed by a receding hairline',
    "Embarrassed by a widow's peak",
    'Embarrassed by a forehead that seems too large',
    'Embarrassed by a forehead that seems too small',
    'Embarrassed by a brow that looks severe',
    'Embarrassed by a brow that looks timid',
    'Embarrassed by a brow that looks tired',
    'Embarrassed by a brow that looks anxious',
    'Embarrassed by a brow that looks flat',
    'Embarrassed by a brow that looks old',
    'Embarrassed by a brow that looks plain',
    'Embarrassed by a brow that looks harsh',
    'Embarrassed by a brow that looks weak',
    'Embarrassed by a brow that looks untidy',
    'Embarrassed by a brow that seems unbalanced',
    'Embarrassed by a brow that seems too dark',
    'Embarrassed by a brow that seems too pale',
    'Embarrassed by a brow that seems too low',
    'Embarrassed by a brow that seems too high',
    'Embarrassed by a brow that seems too close',
    'Embarrassed by a brow that seems too far apart',
    'Embarrassed by a forehead marked by lines',
    'Embarrassed by a forehead marked by worry',
    'Embarrassed by a forehead marked by sun',
    'Embarrassed by a forehead marked by scowling',
    'Embarrassed by a forehead marked by age',
    'Embarrassed by a forehead that draws notice',
    'Embarrassed by a forehead that looks awkward',
    'Embarrassed by a forehead that looks severe',
    'Self-conscious about small eyes',
    'Self-conscious about large eyes',
    'Self-conscious about deep-set eyes',
    'Self-conscious about wide-set eyes',
    'Self-conscious about close-set eyes',
    'Self-conscious about watery eyes',
    'Self-conscious about tired eyes',
    'Self-conscious about red-rimmed eyes',
    'Self-conscious about uneven eyes',
    'Self-conscious about drooping eyes',
    'Self-conscious about bulging eyes',
    'Self-conscious about sunken eyes',
    'Self-conscious about sharp eyes',
    'Self-conscious about soft eyes',
    'Self-conscious about sleepy eyes',
    'Self-conscious about frowning eyes',
    'Self-conscious about fearful eyes',
    'Self-conscious about dull eyes',
    'Self-conscious about bright eyes that seem too eager',
    'Self-conscious about eyes that seem too hard',
    'Self-conscious about eyes that seem too plain',
    'Self-conscious about eyes that look cross',
    'Self-conscious about eyes that look weak',
    'Self-conscious about eyes that look hollow',
    'Self-conscious about eyes that look puffy',
    'Self-conscious about eyes that look strained',
    'Self-conscious about eyes that look aged',
    'Self-conscious about eyes that look tired',
    'Self-conscious about eyes that look restless',
    'Self-conscious about eyes that look timid',
    'Self-conscious about eyes that look severe',
    'Self-conscious about eyes that look too close',
    'Self-conscious about eyes that look too far apart',
    'Self-conscious about eyes that do not match',
    'Self-conscious about eyes with an unfriendly cast',
    'Self-conscious about eyes with a nervous cast',
    'Self-conscious about eyes with a startled cast',
    'Self-conscious about eyes with a suspicious cast',
    'Self-conscious about eyes with a vacant cast',
    'Self-conscious about eyes with a pleading cast',
    'Self-conscious about eyes with a cold cast',
    'Self-conscious about eyes with a harsh cast',
    'Self-conscious about eyes that seem unblinking',
    'Self-conscious about eyes that seem too prominent',
    'Self-conscious about eyes that seem too hidden',
    'Self-conscious about eyes that seem listless',
    'Self-conscious about eyes that seem sleepy',
    'Self-conscious about eyes that seem unguarded',
    'Self-conscious about eyes that seem ashamed',
    'Self-conscious about eyes that seem unsteady',
    'Uneasy about a long nose',
    'Uneasy about a short nose',
    'Uneasy about a broad nose',
    'Uneasy about a narrow nose',
    'Uneasy about a hooked nose',
    'Uneasy about a flat nose',
    'Uneasy about a pointed nose',
    'Uneasy about a blunt nose',
    'Uneasy about a crooked nose',
    'Uneasy about an uneven nose',
    'Uneasy about a pinched nose',
    'Uneasy about a fleshy nose',
    'Uneasy about a delicate nose',
    'Uneasy about a heavy nose',
    'Uneasy about a turned-up nose',
    'Uneasy about a drooping nose',
    'Uneasy about a sharp nose',
    'Uneasy about a coarse nose',
    'Uneasy about a prominent nose',
    'Uneasy about a small nose',
    'Uneasy about a large nose',
    'Uneasy about a nose that seems awkward',
    'Uneasy about a nose that seems blunt',
    'Uneasy about a nose that seems too thin',
    'Uneasy about a nose that seems too wide',
    'Uneasy about a nose that seems too strong',
    'Uneasy about a nose that seems too weak',
    'Uneasy about a nose that draws attention',
    'Uneasy about a nose that seems ill-shaped',
    'Uneasy about a nose that seems ungraceful',
    'Uneasy about a nose that seems plain',
    'Uneasy about a nose that seems harsh',
    'Uneasy about a nose that seems old',
    'Uneasy about a nose that seems weathered',
    'Uneasy about a nose that seems too red',
    'Uneasy about a nose that seems too pale',
    'Uneasy about a nose that seems marked',
    'Uneasy about a nose that seems uneven',
    'Uneasy about a nose that seems badly proportioned',
    'Uneasy about a nose that seems awkward in profile',
    'Uneasy about a nose that makes the face look stern',
    'Uneasy about a nose that makes the face look severe',
    'Uneasy about a nose that makes the face look common',
    'Uneasy about a nose that looks coarse',
    'Uneasy about a nose that looks fragile',
    'Uneasy about a nose that looks wide at the base',
    'Uneasy about a nose that looks pinched at the bridge',
    'Uneasy about a nose that looks crooked in a mirror',
    'Uneasy about a nose that looks too sharp',
    'Uneasy about a nose that looks too flat',
    'Mortified by a small mouth',
    'Mortified by a large mouth',
    'Mortified by a thin mouth',
    'Mortified by a wide mouth',
    'Mortified by a tight mouth',
    'Mortified by a drooping mouth',
    'Mortified by a crooked mouth',
    'Mortified by a mouth that looks severe',
    'Mortified by a mouth that looks weak',
    'Mortified by a mouth that looks plain',
    'Mortified by a mouth that looks too old',
    'Mortified by a mouth that looks too serious',
    'Mortified by a mouth that looks too soft',
    'Mortified by a mouth that seems awkward when smiling',
    'Mortified by a mouth that seems too broad when speaking',
    'Mortified by lips that seem too thin',
    'Mortified by lips that seem too full',
    'Mortified by lips that seem chapped',
    'Mortified by lips that seem uneven',
    'Mortified by lips that seem pale',
    'Mortified by lips that seem too red',
    'Mortified by a smile that looks forced',
    'Mortified by a smile that looks crooked',
    'Mortified by a smile that looks awkward',
    'Mortified by a smile that looks unkind',
    'Mortified by a smile that shows too much gum',
    'Mortified by a smile that shows too little warmth',
    'Mortified by teeth that are crooked',
    'Mortified by teeth that are crowded',
    'Mortified by teeth that are missing',
    'Mortified by teeth that are discolored',
    'Mortified by teeth that are uneven',
    'Mortified by teeth that look too small',
    'Mortified by teeth that look too large',
    'Mortified by teeth that seem neglected',
    'Mortified by teeth that seem imperfect',
    'Mortified by teeth that seem weak',
    'Mortified by teeth that seem stained',
    'Mortified by a bite that looks awkward',
    'Mortified by a jaw that looks tense when speaking',
    'Mortified by a jaw that looks heavy when smiling',
    'Mortified by a chin that looks too close to the mouth',
    'Mortified by a mouth that looks stern in repose',
    'Mortified by a mouth that looks pinched with age',
    'Mortified by a mouth that looks sour',
    'Mortified by a mouth that looks severe in profile',
    'Mortified by a mouth that seems difficult to soften',
    'Mortified by a smile that feels too rare',
    'Mortified by a smile that feels too obvious',
    'Mortified by a laugh line that seems too deep',
    'Chagrined by a very pale complexion',
    'Chagrined by a very flushed complexion',
    'Chagrined by a sallow complexion',
    'Chagrined by a blotchy complexion',
    'Chagrined by a freckled complexion',
    'Chagrined by a blemished complexion',
    'Chagrined by a rough complexion',
    'Chagrined by a dull complexion',
    'Chagrined by a weathered complexion',
    'Chagrined by a pitted complexion',
    'Chagrined by a shiny complexion',
    'Chagrined by a dry complexion',
    'Chagrined by a waxy complexion',
    'Chagrined by a ruddy complexion',
    'Chagrined by a yellowed complexion',
    'Chagrined by a mottled complexion',
    'Chagrined by a spotty complexion',
    'Chagrined by a marked complexion',
    'Chagrined by a stained complexion',
    'Chagrined by a uneven complexion',
    'Chagrined by a colorless complexion',
    'Chagrined by a tired-looking complexion',
    'Chagrined by a strained-looking complexion',
    'Chagrined by a sun-reddened complexion',
    'Chagrined by a wind-chapped complexion',
    'Chagrined by a blemish-prone complexion',
    'Chagrined by a sensitive complexion',
    'Chagrined by a delicate complexion that reddens easily',
    'Chagrined by skin that looks too thin',
    'Chagrined by skin that looks too thick',
    'Chagrined by skin that looks too rough',
    'Chagrined by skin that looks too smooth',
    'Chagrined by skin that looks damaged by the weather',
    'Chagrined by skin that looks damaged by chores',
    'Chagrined by skin that looks aged too soon',
    'Chagrined by skin that looks tired',
    'Chagrined by skin that looks dull',
    'Chagrined by skin that looks uneven in tone',
    'Chagrined by skin that looks marked by spots',
    'Chagrined by skin that looks marked by lines',
    'Chagrined by skin that looks marked by burns',
    'Chagrined by skin that looks marked by cold',
    'Chagrined by skin that looks marked by work',
    'Chagrined by skin that looks blemished by youth',
    'Chagrined by skin that looks blemished by stress',
    'Chagrined by skin that looks unclean',
    'Chagrined by skin that looks fragile',
    'Chagrined by skin that looks coarse',
    'Chagrined by skin that looks neglected',
    'Sensitive about thin hair',
    'Sensitive about heavy hair',
    'Sensitive about flat hair',
    'Sensitive about flyaway hair',
    'Sensitive about coarse hair',
    'Sensitive about fine hair',
    'Sensitive about dry hair',
    'Sensitive about oily hair',
    'Sensitive about dull hair',
    'Sensitive about lifeless hair',
    'Sensitive about untidy hair',
    'Sensitive about unruly hair',
    'Sensitive about frizzy hair',
    'Sensitive about stiff hair',
    'Sensitive about stringy hair',
    'Sensitive about patchy hair',
    'Sensitive about brittle hair',
    'Sensitive about knotted hair',
    'Sensitive about hair that will not hold a style',
    'Sensitive about hair that looks limp',
    'Sensitive about hair that looks messy',
    'Sensitive about hair that looks sparse',
    'Sensitive about hair that looks too thick',
    'Sensitive about hair that looks too dark',
    'Sensitive about hair that looks too light',
    'Sensitive about hair that looks faded',
    'Sensitive about hair that looks dusty',
    'Sensitive about hair that looks rough',
    'Sensitive about hair that looks plain',
    'Sensitive about hair that looks old',
    'Sensitive about hair that looks dull',
    'Sensitive about hair that looks dry in the light',
    'Sensitive about hair that looks greasy by noon',
    'Sensitive about hair that looks flat at the crown',
    'Sensitive about hair that looks thin at the temples',
    'Sensitive about hair that looks unevenly cut',
    'Sensitive about hair that looks over-ornamented',
    'Sensitive about hair that looks under-ornamented',
    'Sensitive about hair that looks unruly in wind',
    'Sensitive about hair that looks difficult to pin',
    'Sensitive about hair that looks too severe when dressed',
    'Sensitive about hair that looks too modest when dressed',
    'Sensitive about hair that looks neglected at the ends',
    'Sensitive about hair that looks damaged by ribbons',
    'Sensitive about hair that looks damaged by powder',
    'Sensitive about hair that looks damaged by heat',
    'Sensitive about hair that looks damaged by weather',
    "Sensitive about hair that looks less graceful than others'",
    'Sensitive about hair that looks unbecoming under a cap',
    'Insecure about a short neck',
    'Insecure about a long neck',
    'Insecure about a thick neck',
    'Insecure about a thin neck',
    'Insecure about a stiff neck',
    'Insecure about a weak neck',
    'Insecure about a narrow neck',
    'Insecure about a broad neck',
    'Insecure about a neck that looks too tense',
    'Insecure about a neck that looks too exposed',
    'Insecure about a neck that looks too plain',
    'Insecure about a neck that looks too old',
    'Insecure about a neck that looks fragile',
    'Insecure about a neck that looks awkward in profile',
    'Insecure about a neck that seems ungraceful',
    'Insecure about shoulders that slope too much',
    'Insecure about shoulders that sit too high',
    'Insecure about shoulders that seem narrow',
    'Insecure about shoulders that seem broad',
    'Insecure about shoulders that seem uneven',
    'Insecure about shoulders that seem tense',
    'Insecure about shoulders that seem stooped',
    'Insecure about shoulders that seem square',
    'Insecure about shoulders that seem plain',
    'Insecure about shoulders that seem hard',
    'Insecure about shoulders that seem weak',
    'Insecure about shoulders that seem bony',
    'Insecure about shoulders that seem too exposed',
    'Insecure about shoulders that seem too rigid',
    'Insecure about shoulders that seem too low',
    'Insecure about a neckline that draws unkind attention',
    'Insecure about a neckline that seems awkward',
    'Insecure about a posture that makes the neck look strained',
    'Insecure about a neck that seems marked by age',
    'Insecure about a neck that seems marked by work',
    'Insecure about a neck that seems marked by worry',
    'Insecure about shoulders that make her look unformed',
    'Insecure about shoulders that make her look heavy',
    'Insecure about shoulders that make her look timid',
    'Insecure about shoulders that make her look stern',
    'Insecure about shoulders that make her look awkward',
    'Insecure about shoulders that make her look common',
    'Insecure about shoulders that make her look older than she is',
    'Insecure about shoulders that never seem to sit right',
    'Distressed by a too slight figure',
    'Distressed by a too heavy figure',
    'Distressed by a straight figure',
    'Distressed by a soft figure',
    'Distressed by a boxy figure',
    'Distressed by a narrow figure',
    'Distressed by a broad figure',
    'Distressed by a thin frame',
    'Distressed by a heavy frame',
    'Distressed by a fragile frame',
    'Distressed by a stubbornly shapeless figure',
    'Distressed by a figure that seems too boyish',
    'Distressed by a figure that seems too matronly',
    'Distressed by a figure that seems too flat',
    'Distressed by a figure that seems too round',
    'Distressed by a figure that seems too narrow',
    'Distressed by a figure that seems too stiff',
    'Distressed by a figure that seems too loose',
    'Distressed by a figure that seems too slight to fill a gown',
    'Distressed by a figure that seems too full for fashion',
    'Distressed by a waist that looks too thick',
    'Distressed by a waist that looks too small',
    'Distressed by a waist that looks uneven',
    'Distressed by a waist that looks ill-defined',
    'Distressed by a waist that seems too high',
    'Distressed by a waist that seems too low',
    'Distressed by a torso that seems awkward',
    'Distressed by a torso that seems common',
    'Distressed by a torso that seems plain',
    'Distressed by a torso that seems old',
    'Distressed by a torso that seems youthful in an unbecoming way',
    'Distressed by a shape that never seems graceful',
    'Distressed by a shape that seems hard to dress well',
    'Distressed by a shape that seems hard to hide',
    'Distressed by a shape that seems easy to compare unfavorably',
    'Distressed by a shape that seems less elegant than others',
    'Distressed by a shape that seems awkward in profile',
    'Distressed by a shape that seems awkward from the front',
    'Distressed by a shape that seems awkward from behind',
    'Distressed by a build that seems weak',
    'Distressed by a build that seems heavy',
    'Distressed by a build that seems too delicate',
    'Distressed by a build that seems too sturdy',
    'Distressed by a build that seems uneven',
    'Distressed by a build that seems unbalanced',
    'Distressed by a build that seems plain',
    'Distressed by a build that seems unfeminine',
    'Distressed by a build that seems overworked',
    'Distressed by a build that seems underdeveloped',
    'Mortified over thin arms',
    'Mortified over bony arms',
    'Mortified over heavy arms',
    'Mortified over strong arms',
    'Mortified over weak arms',
    'Mortified over rough arms',
    'Mortified over scarred arms',
    'Mortified over sunburnt arms',
    'Mortified over freckled arms',
    'Mortified over red arms',
    'Mortified over spotty arms',
    'Mortified over veined arms',
    'Mortified over hands that look too large',
    'Mortified over hands that look too small',
    'Mortified over hands that look rough',
    'Mortified over hands that look soft',
    'Mortified over hands that look worn',
    'Mortified over hands that look old',
    'Mortified over hands that look knotted',
    'Mortified over hands that look stained',
    'Mortified over hands that look callused',
    'Mortified over hands that look fragile',
    'Mortified over hands that look awkward',
    'Mortified over hands that look ungainly',
    'Mortified over hands that look too red',
    'Mortified over hands that look too pale',
    'Mortified over hands that look too dry',
    'Mortified over hands that look too coarse',
    'Mortified over fingers that seem crooked',
    'Mortified over fingers that seem long and awkward',
    'Mortified over fingers that seem short and blunt',
    'Mortified over fingers that seem rough from work',
    'Mortified over fingers that seem delicate to the point of weakness',
    'Mortified over nails that look neglected',
    'Mortified over nails that look uneven',
    'Mortified over nails that look stained',
    'Mortified over nails that look bitten',
    'Mortified over wrists that look too thin',
    'Mortified over wrists that look too broad',
    'Mortified over wrists that look too marked',
    'Mortified over arms that look too plain',
    'Mortified over arms that look too severe',
    'Mortified over arms that look too young',
    'Mortified over arms that look too old',
    'Mortified over arms that do not seem elegant',
    'Mortified over hands that never seem graceful',
    'Ashamed of short legs',
    'Ashamed of long legs',
    'Ashamed of thin legs',
    'Ashamed of heavy legs',
    'Ashamed of awkward legs',
    'Ashamed of crooked legs',
    'Ashamed of stiff legs',
    'Ashamed of knobby knees',
    'Ashamed of weak knees',
    'Ashamed of rough knees',
    'Ashamed of bony knees',
    'Ashamed of broad calves',
    'Ashamed of thin calves',
]

        insecurities=[]
        body_ins=[]

        x=randint(0,2)
        y=randint(0,2)

        for i in range(x):
            if gender==f:
                insecurities.append(insecurities_f[randint(0,len(insecurities_f)-1)])
            else:
                insecurities.append(insecurities_m[randint(0,len(insecurities_m)-1)])
        
        for i in range(y):
            if gender==f:
                body_ins.append(body_ins_f[randint(0,len(body_ins_f)-1)])
            else:
                body_ins.append(body_ins_m[randint(0,len(body_ins_m)-1)])

        character_code["Insecurities"]["Social"]=insecurities
        character_code["Insecurities"]["Physical"]=body_ins

        # Needs

        all_needs = [
    "Forgiveness",
    "Self-forgiveness",
    "Acceptance",
    "Love",
    "Care",
    "To move on",
    "Purpose",
    "Purpose beyond survival",
    "Protection",
    "To find meaning in life",
    "Reconciliation with faith",
    "To protect",
    "To give",
    "To be given something",
    "Mentoring",
    "To mentor",
    "To create",
    "To spend time with someone",
    "Safety",
    "Family safety",
    "Group safety",
    "To have a fulfilling career",
    "Financial success",
    "Health",
    "Beauty",
    "Strength",
    "Willpower",
    "Medicine",
    "Rest",
    "Sleep",
    "Surgery",
    "Sobriety",
    "Honesty",
    "Vulnerability",
    "Outward expression",
    "To help others",
    "To sacrifice for others",
    "To believe",
    "Something impossible",
    "To leave",
    "To escape",
    "To be honest with oneself",
    "To tell the truth",
    "To let it all out",
    "Bread",
    "Clean water",
    "Warmth",
    "Shelter",
    "A bed",
    "A roof overhead",
    "Firewood",
    "Clothing",
    "Shoes",
    "Soap",
    "Blankets",
    "Medicine for common ailments",
    "A safe place to sleep",
    "A private corner",
    "A steady meal",
    "Enough food for winter",
    "Salt",
    "Flour",
    "Milk",
    "Grain",
    "Fresh vegetables",
    "Preserved meat",
    "Fruit in season",
    "A warm hearth",
    "Dry clothes",
    "A secure door",
    "A lock",
    "A candle",
    "Lantern light",
    "A quiet night",
    "A clean room",
    "Fresh air",
    "A stable home",
    "A dry floor",
    "Repair",
    "A sense of order",
    "A reliable routine",
    "Enough sleep after labor",
    "A place to wash",
    "A basin of water",
    "A comb",
    "A needle and thread",
    "A spoon",
    "A cup",
    "A table",
    "A chair",
    "A cupboard",
    "Utensils",
    "A pot for cooking",
    "Fuel for the fire",
    "A change of linen",
    "Clean bedding",
    "A quilt",
    "A pillow",
    "A roof that does not leak",
    "A wall that keeps out wind",
    "A floor that is not rotten",
    "A barn or storehouse",
    "A place to keep provisions",
    "A garden",
    "Seeds for planting",
    "A plough",
    "Tools",
    "Work",
    "Useful labor",
    "A craft",
    "An apprenticeship",
    "Training",
    "Knowledge",
    "Literacy",
    "Writing materials",
    "A book",
    "Instruction",
    "A teacher",
    "Practice",
    "Skill",
    "A trade",
    "Steady wages",
    "A fair price",
    "A market for goods",
    "Customers",
    "Patrons",
    "A good reputation",
    "Respect",
    "Honor",
    "Dignity",
    "Pride in work",
    "A lawful living",
    "A future income",
    "Savings",
    "Credit",
    "A promissory note",
    "Safe keeping of money",
    "A place in society",
    "Belonging",
    "Family",
    "Kinship",
    "Companionship",
    "Friendship",
    "Conversation",
    "Understanding",
    "Trust",
    "Loyalty",
    "Affection",
    "Marriage",
    "Courtship",
    "A suitable match",
    "Children",
    "Parenting",
    "Guidance",
    "A home of one’s own",
    "A household",
    "Order in the household",
    "Domestic peace",
    "Good manners",
    "Etiquette",
    "Politeness",
    "Courtesy",
    "Social ease",
    "A calm temper",
    "Patience",
    "Self-control",
    "Temperance",
    "Moderation",
    "Faith",
    "Prayer",
    "A sermon",
    "A congregation",
    "Absolution",
    "Grace",
    "Salvation",
    "A conscience at peace",
    "Hope",
    "Comfort",
    "Mercy",
    "Compassion",
    "Kindness",
    "Generosity",
    "Gratitude",
    "Humility",
    "Guidance from elders",
    "A mentor",
    "Advice",
    "Counsel",
    "Protection from harm",
    "Protection from violence",
    "Protection from hunger",
    "Protection from cold",
    "Protection from fire",
    "Protection from thieves",
    "Protection from mobs",
    "Protection from soldiers",
    "Protection from disease",
    "Protection from scandal",
    "Protection from shame",
    "Protection from debt",
    "Protection from ruin",
    "Protection from betrayal",
    "Protection from mockery",
    "Protection from isolation",
    "Safety in travel",
    "A sturdy carriage",
    "A horse",
    "A companion on the road",
    "A safe crossing",
    "A map or directions",
    "Knowledge of the weather",
    "A place to rest along the way",
    "Permission to travel",
    "A passport or pass",
    "A reason to return",
    "News from home",
    "Letters",
    "A messenger",
    "A trusted confidant",
    "A listening ear",
    "A shoulder to lean on",
    "A private confession",
    "A chance to start over",
    "Redemption",
    "Relief",
    "Peace of mind",
    "Inner strength",
    "Outer strength",
    "A good name",
    "A clean record",
    "Justice",
    "Fair treatment",
    "Equality before the law",
    "A hearing",
    "Representation",
    "A witness",
    "Truth spoken plainly",
    "A promise kept",
    "Reliability",
    "Consistency",
    "Discipline",
    "Order",
    "Structure",
    "Rules that make sense",
    "A clear duty",
    "A role to play",
    "Usefulness",
    "A task completed well",
    "A sense of achievement",
    "Recognition",
    "Praise",
    "Approval",
    "Validation",
    "Encouragement",
    "A kind word",
    "Reassurance",
    "A second chance",
    "Forgiveness from others",
    "Forgiveness in return",
    "A clean conscience",
    "A settled mind",
    "A sound body",
    "A strong back",
    "Strong hands",
    "Strong legs",
    "Good digestion",
    "A clear head",
    "Steady nerves",
    "Good sleep",
    "Fresh air in the lungs",
    "A safe pregnancy",
    "A safe birth",
    "Recovery after illness",
    "A nurse",
    "A healer",
    "A physician",
    "A surgeon",
    "An apothecary",
    "Herbs",
    "Salves",
    "Bandages",
    "Clean water for washing wounds",
    "Time to heal",
    "A break from labor",
    "Rest from duty",
    "A Sabbath",
    "A festival day",
    "Celebration",
    "Music",
    "Dance",
    "Laughter",
    "Play",
    "Leisure",
    "A hobby",
    "Artistry",
    "Creation",
    "Beauty in the world",
    "A pleasant home",
    "A garden to tend",
    "Flowers",
    "Shade in summer",
    "Warmth in winter",
    "Shelter from rain",
    "Protection from mud",
    "Dry shoes",
    "A clean face",
    "Washed hands",
    "Combed hair",
    "Neat clothing",
    "A presentable appearance",
    "Modesty",
    "Privacy",
    "Personal space",
    "Time alone",
    "Time with loved ones",
    "A trusted circle",
    "A family meal",
    "Shared labor",
    "Shared grief",
    "Shared joy",
    "Shared faith",
    "A common purpose",
    "An inheritance",
    "Property",
    "Land",
    "A home place",
    "A workshop",
    "A shop",
    "A stall in the market",
    "A steady client",
    "A good master",
    "A diligent apprentice",
    "A competent servant",
    "A capable spouse",
    "A loyal child",
    "Obedience where needed",
    "Respect where earned",
    "Freedom from fear",
    "Freedom from want",
    "Freedom from shame",
    "Freedom from debtors",
    "Freedom from punishment",
    "Freedom from gossip",
    "Freedom from temptation",
    "Freedom from despair",
    "Freedom from idleness",
    "Freedom from chaos",
    "A settled life",
    "A useful life",
    "A meaningful death",
    "A place remembered kindly",
    "A name passed on well",
    "A family line continued",
    "A household preserved",
    "A trade preserved",
    "Knowledge preserved",
    "Custom preserved",
    "Faith preserved",
    "Courage",
    "Resolve",
    "Endurance",
    "Perseverance",
    "Fortitude",
    "Prudence",
    "Wisdom",
    "Judgment",
    "Temperance in speech",
    "Temperance in drink",
    "Temperance in appetite",
    "Moderation in spending",
    "Carefulness with resources",
    "Good stewardship",
    "A fair bargain",
    "An honest bargain",
    "A timely bargain",
    "A trusted agreement",
    "A sealed contract",
    "The ability to read a contract",
    "The ability to write a letter",
    "The ability to keep accounts",
    "The ability to measure properly",
    "The ability to mend clothing",
    "The ability to cook",
    "The ability to clean",
    "The ability to sew",
    "The ability to preserve food",
    "The ability to farm",
    "The ability to fish",
    "The ability to hunt",
    "The ability to ride",
    "The ability to walk long distances",
    "The ability to carry a burden",
    "The ability to endure heat",
    "The ability to endure cold",
    "The ability to endure pain",
    "The ability to endure grief",
    "The ability to endure uncertainty",
    "The ability to endure loneliness",
    "The ability to endure loss",
    "The ability to endure disappointment",
    "A child taught well",
    "A daughter protected",
    "A son trained",
    "An heir prepared",
    "A mother honored",
    "A father respected",
    "A brother trusted",
    "A sister safe",
    "An elder cared for",
    "A widow supported",
    "An orphan aided",
    "A neighbor helped",
    "A stranger welcomed",
    "Hospitality",
    "A shared table",
    "Clean plates",
    "Enough portions for all",
    "A warm welcome",
    "A quiet house",
    "A cheerful house",
    "A peaceful house",
    "A house of prayer",
    "A house of order",
    "A house of industry",
    "A house of reputation",
    "A house of safety",
    "A house of comfort",
    "A house of discipline",
    "A house of faith",
    "A house of affection",
    "A house of good counsel",
    "A house of clean habits",
    "A house with few quarrels",
    "A house with enough light",
    "A house with enough heat",
    "A house with enough food",
    "A house with enough water",
    "A house with enough room",
    "A house with enough peace",
    "A future for children",
    "A future for grandchildren",
    "A future for the family name",
    "A future for the trade",
    "A future for the farm",
    "A future for the workshop",
    "A future for the household",
    "A future for the soul",
    "A future for the memory",
    "A clear conscience before God",
    "A clear conscience before others",
    "A place in the parish",
    "A place in the town",
    "A place in the village",
    "A place in the church",
    "A place among neighbors",
    "A place among kin",
    "A place in the world",
    "A reason to endure",
    "A reason to rise each morning",
    "A reason to keep going",
    "A reason to hope",
    "A reason to trust",
    "A reason to love",
    "A reason to work",
    "A reason to stay",
    "A reason to return",
    "A reason to forgive",
    "A reason to be forgiven",
    "A reason to change",
    "A reason to improve",
    "A reason to believe in tomorrow",
    "A chance at peace",
    "A chance at dignity",
    "A chance at stability",
    "A chance at abundance",
    "A chance at safety",
    "A chance at belonging",
    "A chance at love",
    "A chance at rest",
    "A chance at healing",
    "A chance at reconciliation",
    "A chance at success",
    "A chance at respectability",
    "A chance at usefulness",
    "A chance at independence",
    "A chance at legacy",
    "A chance at mercy",
    "A chance at grace",
    "A chance at redemption",
    "A chance at a better life",
    "Good weather",
    "A mild winter",
    "A fruitful harvest",
    "Protection from drought",
    "Protection from flood",
    "Protection from famine",
    "Protection from plague",
    "Protection from fire in the home",
    "Protection from failure",
    "Protection from humiliation",
    "Protection from loneliness",
    "Protection from grief without comfort",
    "Protection from unnecessary suffering",
    "Protection from injustice",
    "Protection from harsh masters",
    "Protection from cruel employers",
    "Protection from unkind kin",
    "Protection from false accusation",
    "Protection from being overlooked",
    "Protection from being forgotten",
    "Protection from a wasted life",
    "A stable harvest",
    "Rain at the proper time",
    "Healthy livestock",
    "A mule or ox for labor",
    "Strong fences",
    "A repaired chimney",
    "A sharpened blade",
    "A full pantry",
    "Enough candles for winter evenings",
    "Fresh bread each morning",
    "A trustworthy midwife",
    "Relief from tooth pain",
    "Relief from fever",
    "Relief from loneliness",
    "Relief from shame",
    "Relief from grief",
    "Relief from uncertainty",
    "Relief from debt",
    "Relief from hunger",
    "Relief from exhaustion",
    "A fair landlord",
    "A merciful judge",
    "An honest merchant",
    "A trustworthy physician",
    "A sober father",
    "A faithful spouse",
    "A dependable son",
    "A caring daughter",
    "A loyal servant",
    "A forgiving family",
    "An obedient apprentice",
    "An understanding employer",
    "A peaceful neighborhood",
    "A quiet street at night",
    "A town free of unrest",
    "Protection from riots",
    "Protection from raids",
    "Protection from war",
    "Protection from conscription",
    "Protection from persecution",
    "Protection from imprisonment",
    "Protection from execution",
    "Protection from starvation",
    "Protection from exposure",
    "Protection from abuse",
    "Protection from abandonment",
    "Protection from disgrace",
    "Protection from public humiliation",
    "Protection from false rumors",
    "Protection from envy",
    "Protection from corruption",
    "Protection from exploitation",
    "Protection from greed",
    "Protection from cruelty",
    "Protection from despair",
    "A peaceful conscience",
    "A peaceful death",
    "A proper burial",
    "A prayer said at the grave",
    "Someone to mourn the dead",
    "Someone to remember one’s name",
    "A family gathered together",
    "Children who survive infancy",
    "A home untouched by plague",
    "Clean straw for bedding",
    "Dry grain storage",
    "Reliable trade routes",
    "Safe passage by sea",
    "A successful voyage",
    "Favorable winds",
    "Protection from shipwreck",
    "Enough coin for emergencies",
    "A hidden reserve of savings",
    "A secure inheritance",
    "A lawful claim to land",
    "A signed deed",
    "A witness to agreements",
    "Fair taxation",
    "Mercy from creditors",
    "Mercy from authorities",
    "A pardon",
    "A reduced sentence",
    "An opportunity to repent",
    "An opportunity to rebuild life",
    "A second livelihood",
    "A second chance after failure",
    "A fresh start in a new town",
    "A place to belong after exile",
    "A safe harbor",
    "A stable marriage",
    "Harmony between husband and wife",
    "Healthy children",
    "Well-behaved children",
    "Children with opportunities",
    "Respectful grandchildren",
    "A dutiful heir",
    "A competent successor",
    "A trustworthy steward",
    "Reliable workers",
    "A fair day’s pay",
    "Enough strength to finish work",
    "Enough time to recover from work",
    "Freedom from endless toil",
    "A moment of silence",
    "A peaceful morning",
    "A peaceful evening",
    "Time to reflect",
    "Time to grieve",
    "Time to celebrate",
    "Time to heal emotionally",
    "Time away from duty",
    "Freedom to make choices",
    "Freedom to speak honestly",
    "Freedom to worship openly",
    "Freedom to refuse corruption",
    "Freedom to marry willingly",
    "Freedom to leave harmful situations",
    "Freedom from forced labor",
    "Freedom from coercion",
    "Freedom from manipulation",
    "Freedom from intimidation",
    "Freedom from ridicule",
    "Freedom from shame over poverty",
    "Freedom from constant worry",
    "Freedom from suspicion",
    "Freedom from betrayal by loved ones",
    "Freedom from hopelessness",
    "A clear purpose in life",
    "A calling",
    "A sense of duty fulfilled",
    "A sense of achievement after hardship",
    "Confidence in one’s abilities",
    "Confidence in one’s future",
    "Confidence in one’s faith",
    "Confidence in one’s family",
    "Confidence in one’s judgment",
    "Confidence in tomorrow",
    "An opportunity to prove oneself",
    "A chance to earn trust",
    "A chance to regain honor",
    "A chance to learn from mistakes",
    "A chance to make amends",
    "A chance to contribute meaningfully",
    "A chance to protect others",
    "A chance to be remembered fondly",
    "A chance to leave behind wisdom",
    "A chance to leave behind prosperity",
    "A reliable clock or bell",
    "Knowledge of the seasons",
    "Knowledge of planting times",
    "Knowledge of healing remedies",
    "Knowledge of local laws",
    "Knowledge of scripture",
    "Knowledge passed down through generations",
    "Stories from elders",
    "Family traditions",
    "A connection to ancestry",
    "A sense of continuity",
    "A preserved family history",
    "A household Bible",
    "A treasured keepsake",
    "A meaningful heirloom",
    "A wedding ring",
    "A christening",
    "A proper wedding ceremony",
    "A peaceful funeral",
    "A respected family name",
    "Recognition from the community",
    "Acceptance into society",
    "A seat at the table",
    "A voice in important matters",
    "The ability to defend oneself verbally",
    "The ability to negotiate fairly",
    "The ability to remain calm under pressure",
    "The ability to persuade others",
    "The ability to inspire trust",
    "The ability to teach children",
    "The ability to comfort the grieving",
    "The ability to lead responsibly",
    "The ability to endure criticism",
    "The ability to forgive others",
    "The ability to forgive oneself",
    "The ability to start again after loss",
    "The ability to maintain dignity in hardship",
    "The ability to remain hopeful during famine",
    "The ability to survive harsh winters",
    "The ability to adapt to changing fortunes",
    "The ability to avoid temptation",
    "The ability to resist corruption",
    "The ability to live within one’s means",
    "The ability to preserve peace in the household",
    "The ability to settle quarrels",
    "The ability to remain honest under pressure",
    "The ability to endure public criticism",
    "The ability to keep family secrets safe",
    "The ability to maintain composure",
    "The ability to recover from embarrassment",
    "The ability to protect vulnerable family members",
    "The ability to guide younger generations",
    "The ability to remain useful in old age",
    "The ability to remain mentally sharp",
    "The ability to continue after tragedy",
    "A trustworthy church leader",
    "A trustworthy magistrate",
    "A trustworthy business partner",
    "A trustworthy traveling companion",
    "A trustworthy messenger",
    "A trustworthy guardian",
    "A trustworthy caretaker",
    "A trustworthy friend during hardship",
    "A trustworthy witness in court",
    "A trustworthy neighbor during emergencies",
    "Good fortune",
    "Steady fortune",
    "Enough prosperity to share with others",
    "Enough prosperity to survive bad years",
    "Enough prosperity to educate children",
    "Enough prosperity to repair property",
    "Enough prosperity to retire from hard labor",
    "Enough prosperity to help aging parents",
    "Enough prosperity to weather poor harvests",
    "Enough prosperity to remain independent",
    "A sense of spiritual peace",
    "A sense of moral clarity",
    "A sense of justice",
    "A sense of personal worth",
    "A sense of usefulness to society",
    "A sense of belonging to something larger",
    "A sense of security in uncertain times",
    "A sense of pride without arrogance",
    "A sense of humility without shame",
    "A sense of emotional stability",
    "Emotional support during grief",
    "Emotional support during illness",
    "Emotional support during failure",
    "Emotional support after loss",
    "Emotional support in old age",
    "Emotional support during childbirth",
    "Emotional support after public disgrace",
    "Emotional support after financial ruin",
    "Emotional support after betrayal",
    "Emotional support during loneliness",
    "A trustworthy spouse during hardship",
    "A faithful friend during conflict",
    "A calm leader during unrest",
    "A stable ruler",
    "A peaceful kingdom",
    "Protection from tyranny",
    "Protection from unjust punishment",
    "Protection from abuse of authority",
    "Protection from arbitrary laws",
    "Protection from famine caused by war",
    "Protection from dangerous roads",
    "Protection from unsafe bridges",
    "Protection from contaminated wells",
    "Protection from spoiled food",
    "Protection from overcrowded conditions",
    "Protection from winter sickness",
    "Protection from workplace injury",
    "Protection from dishonest scales and measures",
    "Protection from fraudulent contracts",
    "Protection from exploitation by employers",
    "Protection from dangerous labor",
    "Protection from crushing taxes",
    "Protection from forced marriage",
    "Protection from abandonment in old age",
    "A warm coat during winter",
    "Strong boots for travel",
    "A reliable cloak in rain",
    "A sturdy walking stick",
    "A secure wagon",
    "A healthy horse",
    "A trained hunting dog",
    "A productive field",
    "A productive orchard",
    "A healthy vineyard",
    "Healthy hens",
    "Healthy sheep",
    "Healthy cattle",
    "Enough wool for clothing",
    "Enough cloth for repairs",
    "Enough thread for sewing",
    "Enough salt for preservation",
    "Enough wood for cooking",
    "Enough tools to complete labor",
    "Enough daylight to finish tasks",
    "Enough rest to recover strength",
    "Enough privacy to think clearly",
    "Enough silence to pray",
    "Enough companionship to avoid isolation",
    "Enough honesty in relationships",
    "Enough patience to raise children",
    "Enough discipline to maintain order",
    "Enough resilience to survive hardship",
    "Enough humility to accept correction",
    "Enough confidence to act decisively",
    "Enough wisdom to avoid ruin",
    "Enough courage to defend loved ones",
    "Enough compassion to aid strangers",
    "Enough restraint to avoid scandal",
    "Enough faith to endure suffering",
    "Enough joy to balance sorrow",
    "Enough hope to continue living",
    "Enough trust to build relationships",
    "Enough forgiveness to restore peace",
    "Enough purpose to endure routine life",
    "Enough opportunity to improve one’s station",
    "Enough support to recover from setbacks",
    "Enough stability to raise a family",
    "Enough independence to make personal choices",
    "Enough security to sleep peacefully",
    "Enough kindness in daily life",
    "Enough mercy after mistakes",
    "Enough understanding between generations",
    "Enough food stored for emergencies",
    "Enough coin to avoid begging",
    "Enough influence to protect one’s family",
    "Enough reputation to be trusted",
    "Enough practical knowledge to survive",
    "Enough social standing to be heard",
    "Enough resilience to survive public shame",
    "Enough patience to endure delays",
    "Enough health to continue working",
    "Enough guidance during youth",
    "Enough care during illness",
    "Enough dignity during poverty",
    "Enough companionship in old age",
    "Enough peace before death",
    "Enough remembrance after death",
    "A life that mattered to someone",
    "A household free from constant conflict",
    "A marriage built on loyalty",
    "A friendship built on trust",
    "A trade built on honesty",
    "A reputation built on integrity",
    "A family united during hardship",
    "A village willing to cooperate",
    "A church willing to forgive",
    "A future not ruled by fear",
    "A childhood free from cruelty",
    "A youth guided wisely",
    "An adulthood with purpose",
    "An old age with comfort",
    "The ability to accept loss gracefully",
    "The ability to comfort frightened children",
    "The ability to remain hopeful after tragedy",
    "The ability to continue working through grief",
    "The ability to preserve traditions",
    "The ability to remain faithful during hardship",
    "The ability to balance duty and compassion",
    "The ability to recognize dishonesty",
    "The ability to remain calm during danger",
    "The ability to survive uncertainty without despair",
    "The ability to trust after betrayal",
    "The ability to rebuild after disaster",
    "The ability to maintain moral principles",
    "The ability to inspire confidence in others",
    "The ability to preserve family unity",
    "The ability to accept help when necessary",
    "The ability to teach useful values",
    "The ability to endure isolation temporarily",
    "The ability to remain disciplined in adversity",
    "The ability to preserve humanity during hardship",
    "A final reconciliation before death",
    "A farewell to loved ones",
    "A blessing from parents",
    "A blessing for children",
    "A peaceful passing",
    "A remembered legacy",
    "A respected grave",
    "A family gathered in mourning",
    "A prayer spoken sincerely",
    "A sense that life had meaning",
    "A sense that sacrifices mattered",
    "A sense that suffering was not wasted",
    "A sense that one was loved",
    "A sense that one was forgiven",
    "A sense that one belonged",
    "A sense that one contributed something worthwhile",
    "A sense that one left the world better than before",

]
        x=randint(1,3)
        needs=[]
        for i in range(x):
            needs.append(all_needs[randint(0,len(all_needs)-1)])

        character_code["Needs"]=needs

        # Self Image

        overall_views=[
            "Very Positive", "Positive", "Leaning Positive", "Neutral", "Leaning Negative", "Negative", "Very Negative"
        ]
        overall_view=overall_views[randint(0,len(overall_views)-1)]

        self_images = [
    'Capable',
    'Confident',
    'Competent',
    'Strong',
    'Resilient',
    'Brave',
    'Disciplined',
    'Wise',
    'Kind',
    'Patient',
    'Calm',
    'Grounded',
    'Trustworthy',
    'Honest',
    'Loyal',
    'Responsible',
    'Mature',
    'Sensible',
    'Thoughtful',
    'Careful',
    'Reliable',
    'Focused',
    'Organized',
    'Productive',
    'Ambitious',
    'Driven',
    'Persistent',
    'Hopeful',
    'Optimistic',
    'Worthy',
    'Lovable',
    'Accepted',
    'Respected',
    'Admired',
    'Valued',
    'Seen',
    'Important',
    'Useful',
    'Needed',
    'Wanted',
    'Safe',
    'Protected',
    'Secure',
    'Stable',
    'Balanced',
    'Centered',
    'Whole',
    'Complete',
    'Enough',
    'Good Enough',
    'Insecure',
    'Self-Doubting',
    'Incompetent',
    'Weak',
    'Fragile',
    'Fearful',
    'Undisciplined',
    'Foolish',
    'Cruel',
    'Impatient',
    'Anxious',
    'Ungrounded',
    'Untrustworthy',
    'Dishonest',
    'Disloyal',
    'Irresponsible',
    'Immature',
    'Impulsive',
    'Careless',
    'Unreliable',
    'Distracted',
    'Disorganized',
    'Inefficient',
    'Unproductive',
    'Aimless',
    'Lazy',
    'Quitting Too Soon',
    'Discouraged',
    'Pessimistic',
    'Unworthy',
    'Unlovable',
    'Rejected',
    'Disrespected',
    'Overlooked',
    'Misunderstood',
    'Undervalued',
    'Invisible',
    'Insignificant',
    'Useless',
    'Unneeded',
    'Unwanted',
    'Unsafe',
    'Exposed',
    'Insecure',
    'Unstable',
    'Off-Balance',
    'Scattered',
    'Broken',
    'Incomplete',
    'Not Enough',
    'Seeing oneself as undisciplined among friends',
    'Feeling like recovering',
    'Seeing oneself as a drifter in the workshop',
    'A person who is resilient at the table',
    'Feeling like tolerated',
    'A person who feels strong in the church pews',
    'A person who seems a drifter among children',
    'A person who can be unproductive',
    'A person who fears they are too much before elders',
    'A person who is numb among friends',
    'Feeling like false to myself',
    'Seeing oneself as whole',
    'Imagining oneself as forgiving',
    'Thinking of oneself as a person with depth in the marketplace',
    'A person who can be a victim in the parlor',
    'Seeing oneself as a difficult child when speaking',
    'A person who seems open when being trusted',
    'A person who is seen as seen',
    'A person who seems tolerated',
    'Thinking of oneself as capable under pressure',
    'Seeing oneself as whole when making decisions',
    'A person who seems needily attached before elders',
    'Imagining oneself as persistent when making decisions',
    'A person who seems careless in the town',
    'A person who is seen as accepted in the town',
    'A person who is severe when asked to decide',
    'A person who cannot be forced among masters',
    'A person who believes they are useless under pressure',
    'A self-image of being practical when plans change',
    'Seeing oneself as hopeful when being trusted',
    'Imagining oneself as out of alignment in the mirror of other people',
    'A person who seems a person with little substance in public',
    'Believing oneself to be accepted when being judged',
    'Thinking of oneself as elegant among children',
    'A person who is whole among family',
    'A person who cannot be a wound',
    'A person who believes they are useful',
    'Seeing oneself as unneeded when asked to decide',
    'A person who believes they are rigid',
    'Seeing oneself as good enough among rivals',
    'A person who can be secure in my identity among friends',
    'A person who fears they are confident in the parlor',
    'A person who cannot be demanding of myself among masters',
    'Thinking of oneself as cruel',
    'A person who can be confident',
    'A person who is seen as harsh with myself in the town',
    'Seeing oneself as a person who can be trusted among servants',
    'A person who seems out of place in public',
    'A person who believes they are reliable when compared to others',
    'A person who cannot be too much when trying again',
    'A person who can be competent in study',
    'A person who fears they are a person with depth when being watched',
    'A self-image of being fragile',
    'Seeing oneself as calm in the mirror of other people',
    'Seeing oneself as stable in prayer',
    'A person who can be a poor friend in the town',
    'A person who cannot be a person who can be trusted when trying again',
    'Feeling like a quitter before strangers',
    'Thinking of oneself as beginner among neighbors',
    'A person who cannot be socially uneasy in study',
    'Feeling like respected',
    'A self-image of being alert when being judged',
    'A person who feels a person who can forgive',
    'Seeing oneself as useless',
    'Seeing oneself as mature',
    'Imagining oneself as ignored when responsible for others',
    'Thinking of oneself as a hindrance',
    'A person who cannot be secure in my identity',
    'A person who feels a person stuck in the past in the mirror of other people',
    'A person who believes they are a person who follows too much',
    'A person who is belonging in trade',
    'A person who seems cruel',
    'A person who is true to myself when grieving',
    'A person who is seen as useful when no one is guiding me',
    'Seeing oneself as irresponsible among rivals',
    'Imagining oneself as discouraged among family',
    'Feeling like a person whose life feels fragmented',
    'Believing oneself to be self-conscious before peers',
    'A person who can be accepted in marriage',
    'A person who believes they are a poor friend in trade',
    'A person who seems not enough',
    'A person who believes they are admired',
    'A person who is a hindrance',
    'Feeling like beginner in love',
    'A person who is confident',
    'Thinking of oneself as out of place when speaking',
    'A person who is seen as a failing parent when uncertain',
    'Feeling like disrespected',
    'A self-image of being accepted',
    'Imagining oneself as disloyal in the marketplace',
    'A person who can be warm in the town',
    'A person who cannot be capable',
    'Believing oneself to be respected when trying again',
    'A person who seems admired',
    'Seeing oneself as a person of shame in hardship',
    'A person who feels brave in the workshop',
    'A person who seems a person whose compass spins when being trusted',
    'Imagining oneself as admired in the church pews',
    'A person who is seen as declining among family',
    'A person who is mature when no one is guiding me',
    'A person who can be safe in marriage',
    'A person who can be strong',
    'A person who cannot be replaceable',
    'Thinking of oneself as mature among neighbors',
    'Feeling like guarded',
    'Believing oneself to be expressive when compared to others',
    'Thinking of oneself as a provocateur at the table',
    'A person who fears they are a difficult child among servants',
    'Seeing oneself as misunderstood among friends',
    'Seeing oneself as unneeded',
    'Thinking of oneself as alive in solitude',
    'Imagining oneself as estranged from myself among friends',
    'A person who can be respected in the marketplace',
    'A person who seems kind',
    'Thinking of oneself as unworthy at home',
    'A person who believes they are mature when asked to decide',
    'Believing oneself to be poised when tired',
    'A person who is seen as authentic at the table',
    'A self-image of being a person who endures among neighbors',
    'A person who cannot be thoughtful among children',
    'A self-image of being useless',
    'A person who believes they are a person others can count on in friendship',
    'Feeling like learner in hardship',
    'Seeing oneself as carried by others among children',
    'A person who is seen as careful among family',
    'Believing oneself to be seen when things go wrong',
    'Believing oneself to be trustworthy',
    'A person who is dismissed when making decisions',
    'A person who believes they are open',
    'A person who fears they are impatient when hopeful',
    'Feeling like out of place',
    'Thinking of oneself as a person with conviction under pressure',
    'A self-image of being polished',
    'Imagining oneself as rough in marriage',
    'Thinking of oneself as forgiving when no one is guiding me',
    'A person who is curious among masters',
    'Seeing oneself as ashamed',
    'A person who feels immature',
    'Seeing oneself as cruel',
    'A person who is seen as belonging when being corrected',
    'A person who feels a drain in study',
    'A person who feels incomplete in conflict',
    'A person who is seen as cruel',
    'A person who cannot be out of place',
    'A person who is kind when helping others',
    'Imagining oneself as adaptable in the parlor',
    'Thinking of oneself as a hindrance among servants',
    'A person who is unhealthy among rivals',
    'Thinking of oneself as a difficult child in the village',
    'A person who is unsure of my identity',
    'A person who is seen as unstable among servants',
    'A person who cannot be insecure when being watched',
    'Feeling like open when being ignored',
    'A person who seems protected among adults',
    'A person who can be out of alignment when responsible for others',
    'A person who believes they are insecure at work',
    'A person who cannot be adaptable when asked to decide',
    'Imagining oneself as grounded among family',
    'Thinking of oneself as pretending in the church pews',
    'A self-image of being productive',
    'A person who can be useful',
    'A person who is a person stuck in the past before strangers',
    'A person who is seen as unbending in the mirror of other people',
    'Feeling like insignificant when no one is guiding me',
    'A self-image of being discouraged among children',
    'Believing oneself to be a person who has lost dignity',
    'A self-image of being a failing parent in hardship',
    'Seeing oneself as disciplined in prayer',
    'A person who can be practical when tired',
    'A person who fears they are self-possessed among children',
    'A person who cannot be impatient before elders',
    'A person who fears they are a person who gives up among adults',
    'A person who believes they are accepted when asked to decide',
    'A person who believes they are socially at ease when expected to perform',
    'A person who seems insensitive when making decisions',
    'Seeing oneself as discouraged about myself in hardship',
    'Imagining oneself as safe when compared to others',
    'Believing oneself to be unneeded',
    'A person who is vibrant',
    'Feeling like immature among children',
    'Imagining oneself as a quitter when grieving',
    'A self-image of being estranged from myself when things go wrong',
    'A person who believes they are a person whose compass spins in the family',
    'A person who believes they are whole when hopeful',
    'Imagining oneself as wise',
    'A person who is scattered when compared to others',
    'A person who is seen as a drifter among family',
    'Feeling like severe when things go well',
    'A self-image of being blocked when helping others',
    'A person who seems green in the town',
    'A person who can be stable when starting over',
    'A self-image of being a person who can trust their own word among rivals',
    'A person who feels adaptable at the table',
    'A person who fears they are a person with little substance',
    'A self-image of being disloyal',
    'Imagining oneself as out of alignment when grieving',
    'Imagining oneself as cultivated when money is short',
    'A person who believes they are a person who endures when things go wrong',
    'A person who fears they are calm when hopeful',
    'A person who is seen as useful',
    'Feeling like flexible in marriage',
    'A person who seems unworthy in the family',
    'Feeling like calm',
    'Believing oneself to be lovable in the village',
    'A person who seems unworthy when being trusted',
    'A person who can be untrustworthy',
    'Imagining oneself as passed over when trying again',
    'A person who is seen as composed in the parlor',
    'A person who fears they are chosen when being watched',
    'A person who feels a blessing',
    'A person who feels curious when money is short',
    'A person who is seen as never enough in marriage',
    'A person who is seen as a person who endures among family',
    'A person who is seen as wise',
    'A person who seems unsafe when being trusted',
    'A self-image of being forgiving when compared to others',
    'A person who seems trapped in marriage',
    'A person who seems stable at the table',
    'A person who is honest in trade',
    'Imagining oneself as a person with little substance in public',
    'Believing oneself to be a wound when no one is guiding me',
    'A person who feels a person with depth when compared to others',
    'A person who can be undisciplined when things go well',
    'A person who is seen as brave when being corrected',
    'Feeling like incapable when making decisions',
    'Feeling like a person of compromise when being trusted',
    'A person who seems enough among masters',
    'A person who can be impractical',
    'A person who can be a person who leads',
    'A person who believes they are admired when helping others',
    'A person who feels ready when making decisions',
    'A self-image of being proud of myself in the church pews',
    'Feeling like grounded',
    'A person who cannot be insensitive when hopeful',
    'A person who is seen as a burden among adults',
    'A self-image of being incapable when speaking',
    'A person who is fearful',
    'A person who seems clear-minded when asked for advice',
    'A person who cannot be a provocateur when leading others',
    'A person who is seen as a poor friend when helping others',
    'A person who is seen as compassionate when making decisions',
    'Thinking of oneself as worthy in study',
    'Feeling like declining in the parlor',
    'A person who cannot be broken in the church pews',
    'A person who is seen as a source of trouble',
    'A person who is seen as alert when expected to perform',
    'Thinking of oneself as trustworthy in the church pews',
    'Feeling like whole before peers',
    'A self-image of being steady when compared to others',
    'Thinking of oneself as productive',
    'A person who cannot be shaky',
    'Believing oneself to be a burden in the parlor',
    'A self-image of being steady when hopeful',
    'A person who can be numb before peers',
    'Thinking of oneself as immature',
    'A person who fears they are respected',
    'A person who can be careless when being trusted',
    'A person who seems dishonest in the village',
    'A person who believes they are invisible',
    'Feeling like unsafe',
    'A person who believes they are in alignment among family',
    'A person who cannot be whole when tired',
    'Thinking of oneself as a person who folds under pressure when things go well',
    'A person who feels purposeful in love',
    'A person who is seen as trustworthy in the church pews',
    'Feeling like harsh with myself in the workshop',
    'Feeling like prepared',
    'Seeing oneself as reliable at the table',
    'A person who can be a person who disappears in a storm when hopeful',
    'A self-image of being worthy when speaking',
    'Thinking of oneself as out of place in the workshop',
    'Feeling like harsh with myself in the church pews',
    'Seeing oneself as a drifter under pressure',
    'Believing oneself to be demanding of myself in the village',
    'A self-image of being passed over',
    'Thinking of oneself as steady when tired',
    'A person who can be wise',
    'A person who is severe in the mirror of other people',
    'Seeing oneself as a person hard to trust in friendship',
    'A person who is seen as wounded when trying again',
    'A self-image of being grounded under pressure',
    'A person who fears they are a person stuck in the past at the table',
    'A person who seems brave when being trusted',
    'A person who believes they are seen',
    'A person who cannot be uncultivated when making decisions',
    'A person who feels unprepared',
    'A person who fears they are a burden in the workshop',
    'Imagining oneself as unprepared when helping others',
    'A person who seems honest before elders',
    'A person who is prepared when uncertain',
    'A person who seems at home in myself when being judged',
    'A person who can be incapable',
    'Thinking of oneself as protected in study',
    'A person who is too much when compared to others',
    'A person who is dishonest before strangers',
    'Imagining oneself as purposeful in the mirror of other people',
    'A person who can be dishonest in the church pews',
    'A person who cannot be mature when speaking',
    'A person who is seen as a person who needs guidance in study',
    'Believing oneself to be static at the table',
    'A person who is grounded among family',
    'Seeing oneself as undisciplined in study',
    'A person who fears they are unneeded in the mirror of other people',
    'Thinking of oneself as a drain among friends',
    'A person who fears they are a person who follows too much when hopeful',
    'A person who can be clear-minded',
    'Feeling like a person hard to trust when responsible for others',
    'Believing oneself to be impulsive among friends',
    'A person who believes they are scattered when helping others',
    'A person who cannot be brave at home',
    'A person who is seen as needed when being ignored',
    'A person who seems soft in the village',
    'A person who cannot be a person who follows too much when leading others',
    'A person who cannot be cultivated when compared to others',
    'A person who can be wounded before strangers',
    'Feeling like a person who has lost dignity among rivals',
    'A person who fears they are dependent',
    'Imagining oneself as mature',
    'A person who believes they are rigid among rivals',
    'A person who believes they are useless in the mirror of other people',
    'Seeing oneself as patient in trade',
    'A person who can be confident in the village',
    'A person who fears they are unneeded in marriage',
    'A person who believes they are harsh with myself when helping others',
    'A person who is seen as at peace in the workshop',
    'Imagining oneself as whole when being corrected',
    'A person who is seen as a person who needs guidance in the marketplace',
    'Seeing oneself as lovable among servants',
    'A person who is seen as whole',
    'Seeing oneself as lazy when tired',
    'A person who is seen as misunderstood',
    'A self-image of being impractical',
    'A self-image of being shaky when leading others',
    'A person who is thoughtful in hardship',
    'A person who is healing in the town',
    'Believing oneself to be safe',
    'A person who fears they are enough among family',
    'A person who feels invisible under pressure',
    'A person who seems self-punishing when grieving',
    'A person who seems confident when grieving',
    'A person who seems growing before elders',
    'A person who can be forgiving',
    'Thinking of oneself as independent among children',
    'Thinking of oneself as out of place among servants',
    'A person who is a source of trouble',
    'Feeling like whole',
    'Imagining oneself as healthy among servants',
    'Thinking of oneself as fearful among rivals',
    'A self-image of being healing in love',
    'A person who is seen as tender among servants',
    'A person who believes they are tolerated when trying again',
    'Imagining oneself as beloved when asked to decide',
    'A person who feels impatient',
    'A person who believes they are undervalued in the parlor',
    'A person who seems anxious among servants',
    'A person who can be worthy when being ignored',
    'A person who is seen as mature at work',
    'Imagining oneself as elegant when things go wrong',
    'Feeling like secure in my identity',
    'A person who cannot be open when expected to perform',
    'Thinking of oneself as a person who endures in the town',
    'A person who fears they are merciful when speaking',
    'A person who fears they are absent in the parlor',
    'Seeing oneself as invisible under pressure',
    'A person who seems free when being judged',
    'Seeing oneself as a person of substance when plans change',
    'Thinking of oneself as unsafe',
    'Imagining oneself as harsh with myself when being ignored',
    'A person who fears they are bound in trade',
    'Feeling like a person who lowers standards at the table',
    'A person who cannot be protected among family',
    'Seeing oneself as a person of compromise among servants',
    'A person who is unworthy in the village',
    'A self-image of being wise',
    'Seeing oneself as aimless in hardship',
    'Believing oneself to be good enough among adults',
    'A person who seems elegant when compared to others',
    'A person who feels unneeded when things go wrong',
    'Seeing oneself as a burden among children',
    'A self-image of being prepared when asked for advice',
    'A person who can be self-conscious',
    'A person who fears they are self-critical',
    'A person who seems guarded',
    'A person who seems centered in the marketplace',
    'Thinking of oneself as incomplete in study',
    'A person who fears they are disciplined at work',
    'Feeling like a person who disappears in a storm at the table',
    'A person who believes they are trustworthy',
    'Believing oneself to be a person with conviction',
    'A person who fears they are valuable',
    'Feeling like a person with backbone among family',
    'A person who believes they are thoughtful when trying again',
    'Thinking of oneself as needed',
    'A person who cannot be impatient',
    'Believing oneself to be safe in the family',
    'A self-image of being resentful',
    'A person who believes they are admired when being ignored',
    'A self-image of being organized in conflict',
    'Believing oneself to be scattered',
    'Seeing oneself as elegant in the workshop',
    'A person who can be leaning on everyone when responsible for others',
    'Seeing oneself as empathetic among family',
    'A self-image of being graceful among servants',
    'A person who seems foolish in love',
    'A person who fears they are beginner when things go well',
    'Seeing oneself as a burden among adults',
    'Seeing oneself as impractical',
    'Believing oneself to be kind in the village',
    'A person who feels independent when being ignored',
    'A person who is seen as protected among rivals',
    'A person who cannot be useful among adults',
    'A person who feels open in the parlor',
    'A person who is seen as safe when no one is guiding me',
    'A person who believes they are a difficult child in the church pews',
    'A person who can be guarded when things go wrong',
    'A person who fears they are compassionate when plans change',
    'A person who is seen as aimless when being corrected',
    'Imagining oneself as self-punishing when asked for advice',
    'A person who seems a person who follows too much',
    'Seeing oneself as capable',
    'A person who is strong',
    'A person who is seen as bound in the village',
    'A self-image of being alert among masters',
    'Seeing oneself as not ready among neighbors',
    'A person who seems kind in love',
    'A person who feels wanted when leading others',
    'A person who feels replaceable',
    'A person who seems a disappointment',
    'A person who fears they are open',
    'A person who fears they are recovering when asked for advice',
    'A person who believes they are afraid',
    'Feeling like a person with depth among children',
    'A person who cannot be a blessing when trying again',
    'A person who fears they are demanding of myself at the table',
    'Thinking of oneself as unneeded',
    'Imagining oneself as capable before peers',
    'Believing oneself to be trapped in marriage',
    'A person who is seen as responsible',
    'A person who is seen as replaceable',
    'A person who is out of place when helping others',
    'Imagining oneself as unwanted',
    'Imagining oneself as a person of shame in the workshop',
    'Believing oneself to be chosen',
    'A person who feels useful at work',
    'A person who can be adaptable when things go well',
    'A person who feels uncultivated when things go wrong',
    'Feeling like refined when responsible for others',
    'Imagining oneself as cruel',
    'Thinking of oneself as honest',
    'A person who seems wanted in the marketplace',
    'A person who is optimistic',
    'Feeling like wise',
    'A person who believes they are changing',
    'Thinking of oneself as shaky when being corrected',
    'A self-image of being hiding',
    'A person who is unstable in the village',
    'A person who cannot be guarded when responsible for others',
    'A person who fears they are creative among neighbors',
    'A person who is unworthy',
    'A self-image of being a person with little substance in marriage',
    'Imagining oneself as kind when being trusted',
    'A person who is seen as shaky when speaking',
    'A person who is a burden',
    'Believing oneself to be a person of principle when starting over',
    'A person who fears they are leaning on everyone at work',
    'A person who fears they are discouraged in hardship',
    'A person who feels beginner when expected to perform',
    'A person who is foolish',
    'Imagining oneself as forced among masters',
    'Believing oneself to be ignored when responsible for others',
    'Seeing oneself as a provocateur in the church pews',
    'Imagining oneself as forgiving when no one is guiding me',
    'Believing oneself to be admired in trade',
    'Thinking of oneself as a person of substance',
    'A person who feels vibrant',
    'A person who believes they are ignored before peers',
    'A person who seems hiding when grieving',
    'A person who feels impatient when being trusted',
    'A person who seems wounded among masters',
    'A person who can be valued',
    'A person who can be stuck when making decisions',
    'A self-image of being centered in the workshop',
    'A person who can be empathetic in friendship',
    'Imagining oneself as steady',
    'A person who seems incapable',
    'A person who feels warm among rivals',
    'A person who feels a difficult child in friendship',
    'A person who believes they are a person who has lost dignity when no one is guiding me',
    'Imagining oneself as a person who needs guidance',
    'Believing oneself to be wise among adults',
    'A person who believes they are untrustworthy',
    'Seeing oneself as a hindrance in the town',
    'Feeling like patient',
    'A person who cannot be a wound when starting over',
    'Imagining oneself as rough',
    'A person who is true to myself when helping others',
    'A person who feels dishonest among masters',
    'Imagining oneself as strong',
    'A person who seems good enough among servants',
    'A person who is seen as a person who guides when trying again',
    'Believing oneself to be trustworthy at work',
    'A person who seems thoughtful among neighbors',
    'A person who seems ready when plans change',
    'A person who feels stable',
    'A person who cannot be enough when no one is guiding me',
    'Imagining oneself as stable when expected to perform',
    'Imagining oneself as competent among neighbors',
    'Believing oneself to be hopeful when helping others',
    'A person who can be belonging under pressure',
    'Believing oneself to be wanted',
    'A person who fears they are belonging in trade',
    'A person who believes they are growing in the marketplace',
    'Imagining oneself as overlooked among rivals',
    'Believing oneself to be self-possessed',
    'A person who is seen as passed over when tired',
    'A person who is open',
    'A person who is seen as emotionally unavailable among adults',
    'Thinking of oneself as refined among adults',
    'A person who cannot be weak',
    'A person who believes they are belonging when hopeful',
    'Feeling like guarded when being trusted',
    'A person who can be cold when money is short',
    'A person who cannot be in alignment in the town',
    'Feeling like unstable in conflict',
    'A person who seems immature',
    'Imagining oneself as weak when expected to perform',
    'Seeing oneself as steady at work',
    'Believing oneself to be brave when tired',
    'Believing oneself to be a person who endures among children',
    'Feeling like impatient',
    'A self-image of being in alignment in love',
    'A person who cannot be bound in hardship',
    'Seeing oneself as bound under pressure',
    'A person who is seen as trustworthy in public',
    'A self-image of being discouraged',
    'A person who can be unstable when hopeful',
    'A person who feels self-doubting at work',
    'Thinking of oneself as replaceable',
    'Believing oneself to be kind in study',
    'Thinking of oneself as admired when being watched',
    'A self-image of being admired',
    'A person who seems a person with little substance in marriage',
    'A person who fears they are hiding',
    'A person who cannot be competent among family',
    'Believing oneself to be ashamed of myself among children',
    'A person who feels resentful',
    'A person who feels trapped',
    'A person who seems stable',
    'Imagining oneself as kind at the table',
    'A person who fears they are a person who lowers standards in friendship',
    'A person who is bound among friends',
    'A self-image of being dependent in the workshop',
    'Feeling like graceful when asked to decide',
    'A self-image of being insensitive',
    'Imagining oneself as a person with backbone in the town',
    'A person who believes they are undisciplined when hopeful',
    'Believing oneself to be misunderstood in the workshop',
    'A person who believes they are a person with little substance in the marketplace',
    'Feeling like brave before strangers',
    'Imagining oneself as foolish',
    'A person who is a person with backbone in the mirror of other people',
    'A self-image of being refined when no one is guiding me',
    'Thinking of oneself as callous',
    'A person who believes they are useful when no one is guiding me',
    'Thinking of oneself as responsible when asked for advice',
    'A person who is rough-edged when money is short',
    'Believing oneself to be tender when uncertain',
    'A person who believes they are proud of myself when making decisions',
    'Seeing oneself as kind at work',
    'A person who feels scattered when compared to others',
    'Imagining oneself as honest at work',
    'A person who seems useful when being watched',
    'A person who feels awkward before elders',
    'A person who can be without purpose among adults',
    'A person who is seen as resentful',
    'A person who is seen in the marketplace',
    'A person who seems trapped',
    'A person who cannot be a person of principle before elders',
    'Believing oneself to be patient',
    'Believing oneself to be respected',
    'A person who believes they are demanding of myself',
    'A person who is healing in friendship',
    'Believing oneself to be curious among adults',
    'Imagining oneself as expressive in marriage',
    'Believing oneself to be secure in my identity among neighbors',
    'Imagining oneself as rough in hardship',
    'A self-image of being unseen',
    'A person who cannot be blocked when being judged',
    'Thinking of oneself as ashamed',
    'A person who can be out of alignment among servants',
    'A person who can be at war with myself in the parlor',
    'A person who fears they are useful',
    'Believing oneself to be uncultivated at work',
    'A person who seems practical when leading others',
    'Seeing oneself as a poor friend among servants',
    'A person who fears they are reliable when asked to decide',
    'A person who believes they are self-critical',
    'Feeling like responsible in the church pews',
    'Believing oneself to be admired when uncertain',
    'Imagining oneself as guarded',
    'A person who believes they are a difficult child in prayer',
    'Seeing oneself as kind among servants',
    'A person who is seen as a person who yields too easily when expected to perform',
    'A person who believes they are unprepared when being trusted',
    'Believing oneself to be practical',
    'Seeing oneself as socially uneasy among adults',
    'A person who cannot be drained in the village',
    'A person who believes they are unseen in prayer',
    'A person who cannot be disloyal in study',
    'Believing oneself to be needed in the town',
    'Imagining oneself as a person with a stable core',
    'A person who cannot be a person with a voice worth hearing when speaking',
    'Seeing oneself as honored before strangers',
    'A person who cannot be hard in the village',
    'Thinking of oneself as a cynic in the workshop',
    'A person who seems focused in the village',
    'A person who seems false to myself',
    'A person who feels unworthy in the family',
    'A self-image of being ashamed',
    'Feeling like a person who has lost dignity among children',
    'A person who seems strong in the mirror of other people',
    'A person who cannot be ashamed of myself among servants',
    'Feeling like green when being watched',
    'Seeing oneself as irresponsible before elders',
    'A person who is a person who follows too much when grieving',
    'Imagining oneself as healthy',
    'A person who fears they are composed when being corrected',
    'A person who fears they are drained among rivals',
    'A person who believes they are hard',
    'A person who cannot be honest among masters',
    'A person who can be soft',
    'A person who can be accepted in public',
    'A self-image of being shaky',
    'A person who fears they are flustered in hardship',
    'Believing oneself to be impractical when being trusted',
    'Imagining oneself as incomplete in the town',
    'A person who cannot be a person with mixed motives when uncertain',
    'A person who can be competent at work',
    'A person who cannot be a person with little substance in hardship',
    'A person who feels insensitive',
    'A self-image of being steady',
    'A person who feels a person who lowers standards when speaking',
    'A self-image of being a person who leads in the parlor',
    'Believing oneself to be harsh with myself when asked for advice',
    'A person who is open in friendship',
    'A self-image of being a person of shame when being judged',
    'Imagining oneself as pessimistic',
    'A person who is impatient',
    'A person who cannot be afraid when starting over',
    'A person who feels unlovable in the village',
    'A person who is guarded',
    'Imagining oneself as open in public',
    'A person who feels a difficult child',
    'A person who cannot be anxious in friendship',
    'A person who can be disciplined in public',
    'A person who cannot be sensible among masters',
    'Imagining oneself as reliable among rivals',
    'A person who is seen as a person who persists among servants',
    'Imagining oneself as warm in the mirror of other people',
    'A person who feels confused about who I am in the mirror of other people',
    'A self-image of being guarded when helping others',
    'Seeing oneself as shaky among servants',
    'A person who is seen as a blessing when trying again',
    'Thinking of oneself as a person wasting potential when being trusted',
    'A person who is seen as persistent',
    'A person who can be focused among rivals',
    'A person who fears they are fearful',
    'A person who feels safe',
    'A person who is careful when things go wrong',
    'Feeling like not ready in the mirror of other people',
    'A person who fears they are useless in prayer',
    'Feeling like recovering among masters',
    'A person who can be a maker of conflict among rivals',
    'Believing oneself to be compassionate when compared to others',
    'A person who cannot be centered when no one is guiding me',
    'A person who is seen as ashamed when starting over',
    'Feeling like callous when making decisions',
    'Thinking of oneself as optimistic among servants',
    'Thinking of oneself as valuable when uncertain',
    'A person who can be balanced when being judged',
    'A person who is seen as afraid when speaking',
    'A person who feels whole',
    'A person who fears they are drained in public',
    'A self-image of being important at work',
    'A person who can be flexible in conflict',
    'A person who can be out of alignment in the church pews',
    'A person who cannot be brave when being judged',
    'Thinking of oneself as undervalued in the parlor',
    'A person who is seen as alert among family',
    'A self-image of being a person who disappears in a storm',
    'A person who seems insecure',
    'Seeing oneself as grounded',
    'A person who is seen as gentle in trade',
    'A person who believes they are undervalued at the table',
    'Believing oneself to be true to myself in the mirror of other people',
    'A person who seems at war with myself when speaking',
    'Thinking of oneself as free in love',
    'Seeing oneself as tolerated when compared to others',
    'A person who is seen as impatient in the town',
    'A person who fears they are off-balance in friendship',
    'A person who is hiding before peers',
    'A person who fears they are ashamed of myself in the marketplace',
    'Thinking of oneself as weak',
    'Thinking of oneself as compassionate when no one is guiding me',
    'A person who cannot be tender in the village',
    'A person who cannot be undisciplined when making decisions',
    'A person who believes they are empathetic',
    'Believing oneself to be graceful when grieving',
    'Thinking of oneself as broken at the table',
    'Imagining oneself as unsure of my identity in the church pews',
    'A person who feels drained',
    'A person who is impractical at work',
    'A person who seems aimless before peers',
    'A person who can be scattered',
    'Feeling like unpolished when making decisions',
    'Thinking of oneself as clear-minded when being trusted',
    'Thinking of oneself as open',
    'Feeling like irresponsible in the parlor',
    'Thinking of oneself as unwanted when plans change',
    'A person who cannot be static in the parlor',
    'Thinking of oneself as trapped among family',
    'Believing oneself to be a burden',
    'A person who can be cold',
    'A person who is seen as a poor friend when hopeful',
    'A person who cannot be replaceable in hardship',
    'A person who believes they are a person who disappears in a storm in the workshop',
    'A person who can be secure in my identity among neighbors',
    'A person who fears they are out of place',
    'A person who cannot be careful in the town',
    'A person who fears they are proud of myself when tired',
    'A person who seems valuable',
    'A person who feels a burden in the workshop',
    'A person who can be a person with depth in the marketplace',
    'Believing oneself to be a taker when things go wrong',
    'A person who feels disloyal when being judged',
    'A person who seems frozen in the family',
    'Thinking of oneself as insecure in solitude',
    'Seeing oneself as brave among children',
    'A person who is seen as kind when compared to others',
    'Thinking of oneself as grounded',
    'A person who believes they are growing',
    'A person who seems scattered when asked for advice',
    'A person who can be defensive when money is short',
    'A person who seems unstable',
    'A person who fears they are without purpose in the parlor',
    'A person who cannot be wounded',
    'Believing oneself to be graceful among family',
    'A self-image of being a burden when being watched',
    'A person who seems a drifter when things go well',
    'A person who is a person with conviction among family',
    'A person who can be guarded',
    'Thinking of oneself as refined',
    'A person who believes they are pessimistic in the marketplace',
    'A person who seems scattered when starting over',
    'A self-image of being admired in solitude',
    'Seeing oneself as worthy',
    'A person who feels untrustworthy in hardship',
    'A self-image of being beginner among adults',
    'A person who cannot be a person who can be trusted',
    'Thinking of oneself as worthy among masters',
    'A person who feels polished among masters',
    'Thinking of oneself as healthy',
    'A person who cannot be forced among children',
    'Thinking of oneself as wise when being judged',
    'A person who is seen as a person who can trust their own word in the town',
    'A person who seems awkward in the mirror of other people',
    'Imagining oneself as whole',
    'A person who cannot be practical when things go wrong',
    'Believing oneself to be confused about who I am when money is short',
    'A person who fears they are a person with a stable core',
    'A person who fears they are steady in public',
    'A person who can be useless when being judged',
    'A person who is a failing parent when expected to perform',
    'Feeling like secure when no one is guiding me',
    'A person who cannot be belonging',
    'Thinking of oneself as whole',
    'A person who feels a person easy to ignore in the marketplace',
    'Seeing oneself as belonging when being ignored',
    'A person who seems a troublesome worker in the church pews',
    'Feeling like blurred when being watched',
    'Feeling like belonging',
    'Seeing oneself as a person who yields too easily among family',
    'A person who feels estranged from myself among rivals',
    'A person who cannot be off-balance',
    'Thinking of oneself as whole when grieving',
    'A person who seems centered among servants',
    'Imagining oneself as hopeful about myself when uncertain',
    'Seeing oneself as a person who lowers standards when being corrected',
    'Imagining oneself as unsafe',
    'A self-image of being a replaceable member under pressure',
    'Believing oneself to be fragile among friends',
    'A person who feels clear-minded among children',
    'Believing oneself to be driven when helping others',
    'A person who is undisciplined',
    'A person who cannot be absent in conflict',
    'A person who fears they are honest when no one is guiding me',
    'A person who can be a person with little substance in the town',
    'A person who believes they are carried by others in the town',
    'A person who is seen as a taker',
    'A person who cannot be lovable',
    'A self-image of being a person who persists in the workshop',
    'A person who seems useful at home',
    'Believing oneself to be closed off in marriage',
    'Believing oneself to be incompetent in the church pews',
    'A person who can be complete in the marketplace',
    'A person who seems creative in the mirror of other people',
    'A person who can be fragile at the table',
    'A person who cannot be true to myself at the table',
    'A person who cannot be afraid',
    'Thinking of oneself as competent among children',
    'Believing oneself to be weak in trade',
    'Believing oneself to be lovable in the church pews',
    'A person who cannot be respected among neighbors',
    'A person who believes they are at peace at work',
    'A person who is compassionate when being trusted',
    'A person who is seen as a person with a stable core',
    'A person who seems a person with conviction at work',
    'A person who fears they are cruel in the workshop',
    'A person who is defensive when being judged',
    'A self-image of being incompetent before elders',
    'A person who can be cruel',
    'A person who believes they are clouded in the parlor',
    'A self-image of being worthy in the church pews',
    'A person who is seen as mature when making decisions',
    'Seeing oneself as afraid',
    'A person who feels adaptable in the marketplace',
    'A person who fears they are exposed',
    'Feeling like needed',
    'A person who fears they are free in marriage',
    'Believing oneself to be healing in hardship',
    'A person who fears they are a person who leads among rivals',
    'A person who cannot be clouded among rivals',
    'A person who is seen as unstable at work',
    'A person who is seen as balanced in the marketplace',
    'A person who is tolerated',
    'Seeing oneself as untrustworthy when trying again',
    'A person who feels free when being corrected',
    'A person who seems brave',
    'A person who can be honest under pressure',
    'A person who cannot be enough when things go well',
    'A person who seems unsure of my identity',
    'A person who believes they are shaky',
    'Feeling like ignored at work',
    'Believing oneself to be enough when asked to decide',
    'A person who is seen as declining',
    'Thinking of oneself as patient',
    'A person who believes they are valued in trade',
    'Seeing oneself as elegant',
    'A person who can be a failing parent when being judged',
    'A person who is honest at the table',
    'Imagining oneself as incapable',
    'A person who feels belonging among masters',
    'A person who is not enough when speaking',
    'A person who is disorganized when being judged',
    'A person who feels a person stuck in the past',
    'Believing oneself to be careless',
    'Thinking of oneself as tender in public',
    'Believing oneself to be cruel',
    'A person who is needed when hopeful',
    'Seeing oneself as open in conflict',
    'A person who is seen as a maker of conflict',
    'A person who feels driven among adults',
    'Believing oneself to be wise',
    'A person who is trustworthy',
    'A person who feels whole when helping others',
    'Imagining oneself as unpoised when no one is guiding me',
    'Believing oneself to be needed among masters',
    'A person who is seen as driven in the mirror of other people',
    'Believing oneself to be at peace when being corrected',
    'A person who is seen as prepared when asked to decide',
    'A person who feels detached when being corrected',
    'Thinking of oneself as closed-minded when asked for advice',
    'A person who feels out of place',
    'A person who cannot be productive at the table',
    'A person who can be false to myself among adults',
    'Thinking of oneself as respected when things go wrong',
    'A person who can be undervalued among servants',
    'Thinking of oneself as vibrant',
    'A person who is defensive in the workshop',
    'A person who feels a person who yields too easily when being ignored',
    'A person who cannot be a hindrance when things go wrong',
    'A self-image of being a person of substance among neighbors',
    'A person who believes they are a victim in the workshop',
    'A person who believes they are dismissed',
    'A person who seems carried by others in the town',
    'A person who feels ungrounded among rivals',
    'Imagining oneself as cruel in trade',
    'A person who cannot be a person who has lost dignity',
    'A person who feels prepared among family',
    'Imagining oneself as closed-minded when grieving',
    'A person who seems unneeded when leading others',
    'A person who can be weak',
    'A person who is a person who is enough at work',
    'A person who fears they are needed',
    'Thinking of oneself as stable when grieving',
    'Feeling like immature when leading others',
    'Seeing oneself as rough-edged when tired',
    'Seeing oneself as needed in friendship',
    'A person who is seen as safe in the family',
    'Imagining oneself as weak before elders',
]
        self_image=self_images[randint(0,len(self_images)-1)]

        character_code["Self-Image"]["Overall"]=overall_view
        character_code["Self-Image"]["Bias"]=self_image

        # Other

        if age == 0:
            printed_age= "Just born"
        else:
            printed_age=age

        character_code["Basic Info"]["Name"]=name
        character_code["Basic Info"]["Age"]=age

    ### Data
        
        parents_to_chars=["favored","loved","supported wholly","were disappointed in","wanted to improve","regretted","neglected","admired",
                        "worshipped","cared for","stalked","spoilt","hated","resented","abused","played mind games with","hit","assaulted",
                        "exploited","sold","forced themselves on","guided","weren't very present for","protected","sheltered","took it easy with",
                        "taught many things to","feared","were disgusted by","put all responsibilities on","were hot-and-cold with","were unpredictable with",
                        "relied on","mocked","played with","were responsible with","sacrificed","tormented","gave many opportunities to"]
        

        # Relations
        parents_to_char=parents_to_chars[randint(0,len(parents_to_chars)-1)]
        character_code["Backstory"]["Parents Relationship"]=parents_to_char

       
        clipboard="" # for autocopy and autosave
        def autod(*args,end="true"):
            global clipboard
            clipboard+=" ".join(map(str, args))
            if end!="":
                clipboard+="\n"


        if gender==m:
            if injection_activated:
                balding_age=randint(dad["Appearance"]["Balding Age"]-5,dad["Appearance"]["Balding Age"]+5)
            else:
                balding_age=randint(20,70)
        else:
            balding_age=10000
        if injection_activated:
            o=randint(0,1)
            if o==1:
                graying_age=randint(dad["Appearance"]["Graying Age"]-5,dad["Appearance"]["Graying Age"]+5)
            else:
                graying_age=randint(mom["Appearance"]["Graying Age"]-5,mom["Appearance"]["Graying Age"]+5)
        else:
            graying_age=randint(20,70)

        character_code["Appearance"]["Balding Age"]=balding_age
        character_code["Appearance"]["Graying Age"]=graying_age
        character_code["Basic Info"]["Gender"]=gender[6]

     


        ### Printing It Out

        def generate_char():

            

            print("")
            if len(title)!=0:
                print("\033[1;37m>>> "+title.upper()+" "+name.upper()+" "+ surname.upper()+" <<<\033[0m")
            else:
                print("\033[1;37m>>> "+name.upper()+" "+ surname.upper()+" <<<\033[0m")
            print("\033[1;34m-> IDENTITY SHEET\033[0m")
            print("")
            if not is_dead:
                print("                      \033[1;37m"+name+", "+str(printed_age), end="")
            else:
                print("                      \033[1;37m"+name+", dead at age "+str(printed_age),"in",deathyear,"AJ", end="")
            if gender[0]=="He":
                print(" (♂) --> "+alignment+"\033[0m")
            else:
                print(" (♀) --> "+alignment+"\033[0m")
            if len(subjob)!=0:
                print("                     ",job, "-",subjob)
            else:
                print("                     ",job)
            print("")
            print("A",gender[5],"from",origin,"who practices",religion+", and aligns with",political_affiliation,"politically.")
            print(Geno,"was born on",birthdate+", with the bloodtype",blood_type+".",Geno,"now lives in",networth+".")
            if is_dead:
                print("If",geno,"hadn't died,",geno,"would be",current_age,"years old.")
            print("")
            print("    "+Geno+" is often associated with:  ",color.capitalize(),"-",celestial_body,"-",day_of_week,"-",animal,"-",str(randint(0,100)))
            print("")
            dominants_pos=[]
            dominants_neg=[]
            
            print("\033[1;34m-> STATS\033[0m")
            print("")
            print("                      \033[1;37m[Skills]\033[0m")
            print("")

            for i in skill_stats.keys():
                x=""
                for j in range(40-len(i[1])):
                    x+=" "
                x+="  "
                if skill_stats[i]<3:
                    print("\033[91m"+i[1]+"\033[0m",x,end="")
                    dominants_neg.append(i[1])
                else:
                    print(i[1],x,end="")
                for j in range(skill_stats[i]):
                    print("--", end="")
                print("X",end="")
                for j in range(9-skill_stats[i]):
                    print("--", end="")
                if skill_stats[i]>5:
                    dominants_pos.append(i[0])
                    print("  ","\033[92m"+i[0]+"\033[0m")
                else:
                    print("  ",i[0])

            print("")
            print("                      \033[1;37m[Physical]\033[0m")
            print("")

            for i in physical_stats.keys():
                x=""
                for j in range(40-len(i[1])):
                    x+=" "
                x+="  "
                if physical_stats[i]<3:
                    print("\033[91m"+i[1]+"\033[0m",x,end="")
                    dominants_neg.append(i[1])
                else:
                    print(i[1],x,end="")
                for j in range(physical_stats[i]):
                    print("--", end="")
                print("X",end="")
                for j in range(9-physical_stats[i]):
                    print("--", end="")
                if physical_stats[i]>5:
                    dominants_pos.append(i[0])
                    print("  ","\033[92m"+i[0]+"\033[0m")
                else:
                    print("  ",i[0])

            print("")
            print("                      \033[1;37m[Mental]\033[0m")
            print("")
            for i in personality_stats.keys():
                x=""
                for j in range(40-len(i[1])):
                    x+=" "
                x+="  "
                if personality_stats[i]<3:
                    dominants_neg.append(i[1])
                    print("\033[91m"+i[1]+"\033[0m",x,end="")
                else:
                    print(i[1],x,end="")
                for j in range(personality_stats[i]):
                    print("--", end="")
                print("X",end="")
                for j in range(9-personality_stats[i]):
                    print("--", end="")
                if personality_stats[i]>5:
                    dominants_pos.append(i[0])
                    print("  ","\033[92m"+i[0]+"\033[0m")
                else:
                    print("  ",i[0])
            print("")
            print("                      \033[1;37m[Cognitive]\033[0m")
            print("")
            for i in cognitive_stats.keys():
                x=""
                for j in range(40-len(i[1])):
                    x+=" "
                x+="  "
                if cognitive_stats[i]<3:
                    print("\033[91m"+i[1]+"\033[0m",x,end="")
                    dominants_neg.append(i[1])
                else:
                    print(i[1],x,end="")
                for j in range(cognitive_stats[i]):
                    print("--", end="")
                print("X",end="")
                for j in range(9-cognitive_stats[i]):
                    print("--", end="")
                if cognitive_stats[i]>5:
                    dominants_pos.append(i[0])
                    print("  ","\033[92m"+i[0]+"\033[0m")
                else:
                    print("  ",i[0])
            print("")
            print("                      \033[1;37m[Dominant Traits]\033[0m")
            print("")
            print("         Positive Traits"+" "*(40-len("Positive Traits"))+"|                Negative Traits")
            print("")
            if len(dominants_pos)>=len(dominants_neg):
                for i in range(len(dominants_pos)):
                    print("         "+dominants_pos[i], end="")
                    print(" "*(40-len(dominants_pos[i]))+"|", end="")
                    if not i>= len(dominants_neg):
                        print("                "+dominants_neg[i])
                    else:
                        print("")
            else:
                for i in range(len(dominants_neg)):
                    if not i>= len(dominants_pos):
                        print("         "+dominants_pos[i], end="")
                        print(" "*(40-len(dominants_pos[i]))+"|", end="")
                    else:
                        print(" "*40+"|", end="")
                    print("                "+dominants_neg[i])
            print("")
            print("                      \033[1;37m[Mental Issues]\033[0m")
            print("")
            b=0
            for i in issues_stats.keys():
                if issues_stats[i]<4:
                    b+=1
                    x=""
                    a=issues_stats[i]
                    for j in range(50-len(i)):
                        x+=" "
                    x+="  "
                    print("\033[95m"+i+"\033[0m",x,end="")
                    for j in range(a):
                        print("●", end="")
                    for j in range(3-a):
                        print("○", end="")
                    if a==1:
                        print("  (Mild)")
                    elif a==2:
                        print("  (Confirmed)")
                    else:
                        print("  (Major)")
            if b==0:
                print("None!")
            print("")
            
            print("\033[1;34m-> APPEARANCE\033[0m")
            print("")

            print("\033[1;37mBasic Traits\033[0m")
            if Geno=="She":
                print(a_or_an(height[0]).capitalize(),height+",",skin_tone+",",fat_lvl,gender[5]+" with",a_or_an(body_shape[0]),body_shape+"-shaped","body,",breast_size,"breasts, and",f_hips,"hips.")
            else:
                print(a_or_an(height[0]).capitalize(),height+",",skin_tone+",",fat_lvl,gender[5]+" with",a_or_an(body_shape[0]),body_shape+"-shaped","body.")
            if not beard=="no beard":
                print("Has",a_or_an(face_shape[0]),face_shape+"-shaped","face,",eye_color.lower(),eye_shape+"-shaped eyes,",eyebrow_thickness,"brows,",h_tex+",",hair_color.lower(),"hair, and",beard.lower()+".")
            else:
                print("Has",a_or_an(face_shape[0]),face_shape+"-shaped","face,",eye_color.lower(),eye_shape+"-shaped eyes,",eyebrow_thickness,"brows, and",h_tex+",",hair_color.lower(),"hair.")
            if age>=balding_age and age<=balding_age+5:
                print("He is in his early balding stages",end="")
            elif age>balding_age+5 and age<=balding_age+11:
                print("He is in his intermediate balding stages",end="")
            elif age>balding_age+11:
                print("He is in his later balding stages",end="")
            if age>=graying_age and age<=graying_age+5:
                if age<balding_age:
                    print(gender[3],"hair is streaked with gray",end="")
                else:
                    print(", and",gender[2],"hair is streaked with gray",end="")
            elif age>graying_age+5 and age<=graying_age+11:
                if age<balding_age:
                    print(gender[3],"hair is grayed out",end="")
                else:
                    print(", and",gender[2],"hair is grayed out",end="")
            elif age>graying_age+11:
                if age<balding_age:
                    print(gender[3],"hair is completely gray",end="")
                else:
                    print(", and",gender[2],"hair is completely gray",end="")
            if age>=balding_age or age>=graying_age:
                print(".")
            line=""
            if illness!="":
                line+=illness
            if mental_illness!="":
                if line!="":
                    line+=" "+mental_illness
                else:
                    line+=mental_illness
            if physical_impairment!="":
                if line!="":
                    line+=" "+physical_impairment
                else:
                    line+=physical_impairment
            print(line)
            print("")
            print("\033[1;37mPhysical Quirks\033[0m")
            print("              >>",skin_quirk)
            print("              >> hair",h_qui)
            print("              >>",body_quirk)
            print("              >>",face_shape_characteristic)
            print("              >>",eye_char,"eyes")
            if regional_quirk!="":
                print("              >>",regional_quirk)

            print("")
            print("\033[1;34m-> CLOTHES\033[0m")
            print("")
            print("      ",dyes["hat"],wardrobe["hat"])
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠄⠒⠀⠀⠂⠠⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠂⠀⠀⠀⠀⠀⠀⠀⠀⠐⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠨⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                      \033[1;37mCarrying:\033[0m")
            if wardrobe["bag"]!="no bag":
                print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                              ->",dyes["bag"],wardrobe["bag"])
            else:
                print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                              ->",wardrobe["bag"])
            if len(wardrobe["accs"])>0:
                print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                               ->",dyes["accs"][0],wardrobe["accs"][0] )
            else:
                print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ")
            if len(wardrobe["accs"])>1:
                print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠡⡀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                               ->",dyes["accs"][1],wardrobe["accs"][1])
            else:
                print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠡⡀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀    ")
            if len(wardrobe["accs"])>2:
                print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠈⠠⠀⠀⠀⠀⠀⠀⠆⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                                ->",dyes["accs"][2],wardrobe["accs"][2])
            else:
                print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠈⠠⠀⠀⠀⠀⠀⠀⠆⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("  ",dyes["neckwear"],wardrobe["neckwear"])
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠔⠁⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠈⠢⠀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠀⠀⠀⢀⠈⠀⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠀⠀⡀⠁⠀⠀⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⠀⠀⠀⢂⠀⠀⠀⠀⠀⠀")
            print("      ",dyes["top"],wardrobe["top"])
            print("⠀⠀⠀⠀⢀⠄⠀⠀⠀⠀⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⠀⠀⠀⠀⠁⡀⠀⠀⠀⠀")
            print(dyes["overwear"],wardrobe["overwear"])
            print("⠀⠀⠀⠠⠀⠀⠀⠀⠀⡀⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⡀⠀⠀⠀⠀⠈⠄⠀⠀⠀")
            print("⠀⠀⡠⠁⠀⠀⠀⠌⠀⠨⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⡁⠱⡀⠀⠀⠀⠀⠁⠀⠀")
            print("⠠⠁⠀⠀⠀⠀⠂⠀⠀⠨⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⢂⠀⠈⠢⡀⠀⠀⠀⠈⡂")
            print("                                ",dyes["gloves"],wardrobe["gloves"])

            print("⠁⠄⡀⣀⠁⠀⠀⠀⠀⢈;;;⠀⠀⠀⠀⠀⠀⠀;;;;;⠂⠀⠀⠀⠀⠁⠄⢀⠠⠀")
            print("      ",dyes["belt"],wardrobe["belt"])
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⢈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢁⠀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠨⠀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("    ",dyes["bottom"],wardrobe["bottom"])
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠄⠀⠀⠀⠀⠀⠀⠨⡂⠀⠀⠀⠀⠀⠀⡈⠀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠂⠀⠀⠀⠀⠀⠀⢈⠄⠀⠀⠀⠀⠀⠀⢐⠀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠀⠀⠀⠀⢀⠁⠀⠀⠀⠀⠀⠀⠐⢈⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠠⠀⠀⠀⠀⠀⠀⠀⡁⠘⠀⠀⠀⠀⠀⠀⠀⡁⠀⠀⠀⠀⠀⠀⠀⠀")
            print("    ",dyes["socks"],wardrobe["socks"])
            print("⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠂⠀⠁⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀")
            print("⠀⠀⠀⠀⠠⠤⠀⠉⠁⠀⠀⠀⠀⠀⠀⢈⠀⢈⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠐⢀⠀⠀⠀⠀")
            print("    ",dyes["shoes"],wardrobe["shoes"])
            print("⠀⠀⠀⠁⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠁⠀⠀⠈⠀⠠⠠⠠⠠⠠⠄⠁⠀⠀⠀⠀⠀⠀⠀")


            print("")
            print("\033[1;34m-> HABITS\033[0m")
            print("")
            print("\033[1;37mTendencies:\033[0m   -",standing_posture)
            print("              -",chair_posture)
            print("              -",floor_posture)
            print("              -",walking)
            print("              -",tic)
            print("              -",eating_habit)
            print("              -",sleeping_habit)
            print("              - sleeps for",av_sleeping_hour,"hours")
            print("              -",danger_reaction,"to danger")
            print("              -",voice,"voice")
            print("              -",talking_habit)
            print("              -",loving_style,"love")
            print("")
            print("\033[1;37mHobbies:\033[0m      -",bored_habit)
            if hobby!="no hobbies":
                print("              -",hobby)
            if club!="no clubs":
                print("              -",club)
            if cheer!="":
                print("              - attends",cheer)
            print("              -",friend_habit)
            print("              -",lover_habit)
            print("")
            print("\033[1;37mConnections:\033[0m  -",friend_num,"friends")
            print("              -",close_friend_num,"close friends")
            print("              -",work_partner_num,"coworkers")
            print("              -",spouse_num,"spouse")
            print("")
            print("\033[1;34m-> PREFERENCES\033[0m")
            print("")
            print("Food:",taste_food)
            print("Music Genre:",music_taste)
            print("Weather:",weather_fav)
            print("Colors:",color_taste)
            print("Story Genre:",story_taste)
            print(sex_taste[1]+":",sex_taste[0])
            print("")
            print("\033[1;34m-> GOALS\033[0m")
            print("")
            if long_term_project!="none":
                print("    -",long_term_project.capitalize())
            if career_goal!="":
                print("    -",career_goal)
            if health_goal!="":
                print("    -",health_goal)
            if relationship_goal!="":
                print("    -",relationship_goal)
            print("")
            if len(process_project)>0:
                print(Geno+"'s trying to learn:")
                for i in process_project:
                    print("    -",i)
            print("")
            print("\033[1;34m-> FANTASIES\033[0m")
            print("")
            print("    -",ideal_life)
            print("    -",fantasy)
            
            #### BACKSTORY GEN
            print("")
            print("\033[1;34m-> BACKSTORY\033[0m")
            print("")
            if injection_activated:
                print("In",birthyear,"AJ,",name,"was born to",dad["Basic Info"]["Name"],dad["Basic Info"]["Surname"],"and",mom["Basic Info"]["Name"],mom["Basic Info"]["Surname"]+".")
            
            print(gender[3],"parents",parents_to_char,gender[4]+".")
            print("")
            print("Traumatic Experiences:")
            print("")
            b=0
            for i in traumas:
                a=i[2]
                b+=1
                x=""
                for j in range(40-len(i)):
                    x+=" "
                x+="  "
                print("\033[95m"+i[0]+"\033[0m (age "+ str(i[1])+")",x,end="")
                for j in range(a):
                    print("●", end="")
                for j in range(3-a):
                    print("○", end="")
                if a==0:
                    print("  (Mild Impact)")
                elif a==1:
                    print("  (Disruption)")
                elif a==2:
                    print("  (Overwhelming)")
                else:
                    print("  (Paralyzing)")
            if b==0:
                print("None!")
            print("")
            print(Geno,"was raised to be",literacy+".")
            print("")
            print("\033[1;34m-> ROUTINE\033[0m")
            print("")
            b=0
            for t in routines.keys():
                b+=1
                print("At "+str(t)+" o' clock, "+geno+" will, at "+str(routines[t][0])+"%, go to the "+routines[t][1].lower()+".")
            if b==0:
                print("There aren't any places",geno,"habitually frequents.")
            print("")
            print("Other daily routines:")
            b=0
            for r in daily_habits:
                b+=1
                print("-",r)
            print("")
            print("\033[1;34m-> FEARS\033[0m")
            print("")
            print(Geno,"fears:")
            for i in fears:
                b+=1
                print("-",i)
            print("")
            print(gender[3],"petty fears are:")
            b=0
            for i in petty_fears:
                b+=1
                print("-",i)
            if b==0:
                print("Nonexistent.")
            print("")
            print("\033[1;34m-> INSECURITIES\033[0m")
            print("")
            b=0
            for i in insecurities:
                b+=1
                print("-",i)
            for i in body_ins:
                b+=1
                print("-",i)
            if b==0:
                print("None!")

            print("")
            print("\033[1;34m-> VALUES\033[0m")
            print("")
            print(">",value1.capitalize())
            print(">",value2.capitalize())
            print(">",value3.capitalize())
            print("")
            print("\033[1;34m-> DEEP DOWN WISHES"+geno.upper()+"COULD HAVE\033[0m")
            print("")
            for i in needs:
                print(">",i)
            print("")
            print("\033[1;34m-> SELF-IMAGE\033[0m")
            print("")
            print("-",overall_view.capitalize(),"overall")
            print("-",self_image)
            print("")
            print("\033[1;34m-> CODE\033[0m")
            print("")
            print(character_code)

        def generate_char_clipboard():
        
                    
        
                    autod("")
                    if len(title)!=0:
                        autod(">>> "+title.upper()+" "+name.upper()+" "+ surname.upper()+" <<<")
                    else:
                        autod(">>> "+name.upper()+" "+ surname.upper()+" <<<")
                    autod("-> IDENTITY SHEET")
                    autod("")
                    if not is_dead:
                        autod("                      "+name+", "+str(printed_age), end="")
                    else:
                        autod("                      "+name+", dead at age "+str(printed_age),"in",deathyear,"AJ", end="")
                    if gender[0]=="He":
                        autod(" (♂) --> "+alignment+"")
                    else:
                        autod(" (♀) --> "+alignment+"")
                    if len(subjob)!=0:
                        autod("                     ",job, "-",subjob)
                    elif job=="Resource Gatherer":
                        autod("                     ",subjob)
                    else:
                        autod("                     ",job)
                    autod("")
                    autod("A",gender[5],"from",origin,"who practices",religion+", and aligns with",political_affiliation,"politically.")
                    autod(Geno,"was born on",birthdate+", with the bloodtype",blood_type+".",Geno,"now lives in",networth+".")
                    if is_dead:
                        autod("If",geno,"hadn't died,",geno,"would be",current_age,"years old.")
                    autod("")
                    autod("    "+Geno+" is often associated with:  ",color.capitalize(),"-",celestial_body,"-",day_of_week,"-",animal,"-",str(randint(0,100)))
                    autod("")
                    dominants_pos=[]
                    dominants_neg=[]
                    
                    autod("-> STATS")
                    autod("")
                    autod("                      [Skills]")
                    autod("")
        
                    for i in skill_stats.keys():
                        x=""
                        for j in range(40-len(i[1])):
                            x+=" "
                        x+="  "
                        if skill_stats[i]<3:
                            autod(""+i[1]+"",x,end="")
                            dominants_neg.append(i[1])
                        else:
                            autod(i[1],x,end="")
                        for j in range(skill_stats[i]):
                            autod("--", end="")
                        autod("X",end="")
                        for j in range(9-skill_stats[i]):
                            autod("--", end="")
                        if skill_stats[i]>5:
                            dominants_pos.append(i[0])
                            autod("  ",""+i[0]+"")
                        else:
                            autod("  ",i[0])
        
                    autod("")
                    autod("                      [Physical]")
                    autod("")
        
                    for i in physical_stats.keys():
                        x=""
                        for j in range(40-len(i[1])):
                            x+=" "
                        x+="  "
                        if physical_stats[i]<3:
                            autod(""+i[1]+"",x,end="")
                            dominants_neg.append(i[1])
                        else:
                            autod(i[1],x,end="")
                        for j in range(physical_stats[i]):
                            autod("--", end="")
                        autod("X",end="")
                        for j in range(9-physical_stats[i]):
                            autod("--", end="")
                        if physical_stats[i]>5:
                            dominants_pos.append(i[0])
                            autod("  ",""+i[0]+"")
                        else:
                            autod("  ",i[0])
        
                    autod("")
                    autod("                      [Mental]")
                    autod("")
                    for i in personality_stats.keys():
                        x=""
                        for j in range(40-len(i[1])):
                            x+=" "
                        x+="  "
                        if personality_stats[i]<3:
                            dominants_neg.append(i[1])
                            autod(""+i[1]+"",x,end="")
                        else:
                            autod(i[1],x,end="")
                        for j in range(personality_stats[i]):
                            autod("--", end="")
                        autod("X",end="")
                        for j in range(9-personality_stats[i]):
                            autod("--", end="")
                        if personality_stats[i]>5:
                            dominants_pos.append(i[0])
                            autod("  ",""+i[0]+"")
                        else:
                            autod("  ",i[0])
                    autod("")
                    autod("                      [Cognitive]")
                    autod("")
                    for i in cognitive_stats.keys():
                        x=""
                        for j in range(40-len(i[1])):
                            x+=" "
                        x+="  "
                        if cognitive_stats[i]<3:
                            autod(""+i[1]+"",x,end="")
                            dominants_neg.append(i[1])
                        else:
                            autod(i[1],x,end="")
                        for j in range(cognitive_stats[i]):
                            autod("--", end="")
                        autod("X",end="")
                        for j in range(9-cognitive_stats[i]):
                            autod("--", end="")
                        if cognitive_stats[i]>5:
                            dominants_pos.append(i[0])
                            autod("  ",""+i[0]+"")
                        else:
                            autod("  ",i[0])
                    autod("")
                    autod("                      [Dominant Traits]")
                    autod("")
                    autod("         Positive Traits"+" "*(40-len("Positive Traits"))+"|                Negative Traits")
                    autod("")
                    if len(dominants_pos)>=len(dominants_neg):
                        for i in range(len(dominants_pos)):
                            autod("         "+dominants_pos[i], end="")
                            autod(" "*(40-len(dominants_pos[i]))+"|", end="")
                            if not i>= len(dominants_neg):
                                autod("                "+dominants_neg[i])
                            else:
                                autod("")
                    else:
                        for i in range(len(dominants_neg)):
                            if not i>= len(dominants_pos):
                                autod("         "+dominants_pos[i], end="")
                                autod(" "*(40-len(dominants_pos[i]))+"|", end="")
                            else:
                                autod("         "+" "*40+"|", end="")
                            autod("                "+dominants_neg[i])
                    autod("")
                    autod("                      [Mental Issues]")
                    autod("")
                    b=0
                    for i in issues_stats.keys():
                        if issues_stats[i]<4:
                            b+=1
                            x=""
                            a=issues_stats[i]
                            for j in range(50-len(i)):
                                x+=" "
                            x+="  "
                            autod(""+i+"",x,end="")
                            for j in range(a):
                                autod("●", end="")
                            for j in range(3-a):
                                autod("○", end="")
                            if a==1:
                                autod("  (Mild)")
                            elif a==2:
                                autod("  (Confirmed)")
                            else:
                                autod("  (Major)")
                    if b==0:
                        autod("None!")
                    autod("")
                    
                    autod("-> APPEARANCE")
                    autod("")
        
                    autod("Basic Traits")
                    if Geno=="She":
                        autod(a_or_an(height[0]).capitalize(),height+",",skin_tone+",",fat_lvl,gender[5]+" with",a_or_an(body_shape[0]),body_shape+"-shaped","body,",breast_size,"breasts, and",f_hips,"hips.")
                    else:
                        autod(a_or_an(height[0]).capitalize(),height+",",skin_tone+",",fat_lvl,gender[5]+" with",a_or_an(body_shape[0]),body_shape+"-shaped","body.")
                    if not beard=="no beard":
                        autod("Has",a_or_an(face_shape[0]),face_shape+"-shaped","face,",eye_color.lower(),eye_shape+"-shaped eyes,",eyebrow_thickness,"brows,",h_tex+",",hair_color.lower(),"hair, and",beard.lower()+".")
                    else:
                        autod("Has",a_or_an(face_shape[0]),face_shape+"-shaped","face,",eye_color.lower(),eye_shape+"-shaped eyes,",eyebrow_thickness,"brows, and",h_tex+",",hair_color.lower(),"hair.")
                    if age>=balding_age and age<=balding_age+5:
                        autod("He is in his early balding stages",end="")
                    elif age>balding_age+5 and age<=balding_age+11:
                        autod("He is in his intermediate balding stages",end="")
                    elif age>balding_age+11:
                        autod("He is in his later balding stages",end="")
                    if age>=graying_age and age<=graying_age+5:
                        if age<balding_age:
                            autod(gender[3],"hair is streaked with gray",end="")
                        else:
                            autod(", and",gender[2],"hair is streaked with gray",end="")
                    elif age>graying_age+5 and age<=graying_age+11:
                        if age<balding_age:
                            autod(gender[3],"hair is grayed out",end="")
                        else:
                            autod(", and",gender[2],"hair is grayed out",end="")
                    elif age>graying_age+11:
                        if age<balding_age:
                            autod(gender[3],"hair is completely gray",end="")
                        else:
                            autod(", and",gender[2],"hair is completely gray",end="")
                    if age>=balding_age or age>=graying_age:
                        autod(".")
                    line=""
                    if illness!="":
                        line+=illness
                    if mental_illness!="":
                        if line!="":
                            line+=" "+mental_illness
                        else:
                            line+=mental_illness
                    if physical_impairment!="":
                        if line!="":
                            line+=" "+physical_impairment
                        else:
                            line+=physical_impairment
                    autod(line)
                    autod("")
                    autod("Physical Quirks")
                    autod("              >>",skin_quirk)
                    autod("              >> hair",h_qui)
                    autod("              >>",body_quirk)
                    autod("              >>",face_shape_characteristic)
                    autod("              >>",eye_char,"eyes")
                    if regional_quirk!="":
                        autod("              >>",regional_quirk)
        
                    autod("")
                    autod("-> CLOTHES")
                    autod("")
                    autod("      ",dyes["hat"],wardrobe["hat"])
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠄⠒⠀⠀⠂⠠⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠂⠀⠀⠀⠀⠀⠀⠀⠀⠐⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠨⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                      Carrying:")
                    if wardrobe["bag"]!="no bag":
                        autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                              ->",dyes["bag"],wardrobe["bag"])
                    else:
                        autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                              ->",wardrobe["bag"])
                    if len(wardrobe["accs"])>0:
                        autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                               ->",dyes["accs"][0],wardrobe["accs"][0] )
                    else:
                        autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ")
                    if len(wardrobe["accs"])>1:
                        autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠡⡀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                               ->",dyes["accs"][1],wardrobe["accs"][1])
                    else:
                        autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠡⡀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀    ")
                    if len(wardrobe["accs"])>2:
                        autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠈⠠⠀⠀⠀⠀⠀⠀⠆⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                                ->",dyes["accs"][2],wardrobe["accs"][2])
                    else:
                        autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠈⠠⠀⠀⠀⠀⠀⠀⠆⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("  ",dyes["neckwear"],wardrobe["neckwear"])
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠔⠁⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠈⠢⠀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠀⠀⠀⢀⠈⠀⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠀⠀⡀⠁⠀⠀⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⠀⠀⠀⢂⠀⠀⠀⠀⠀⠀")
                    autod("      ",dyes["top"],wardrobe["top"])
                    autod("⠀⠀⠀⠀⢀⠄⠀⠀⠀⠀⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⠀⠀⠀⠀⠁⡀⠀⠀⠀⠀")
                    autod(dyes["overwear"],wardrobe["overwear"])
                    autod("⠀⠀⠀⠠⠀⠀⠀⠀⠀⡀⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⡀⠀⠀⠀⠀⠈⠄⠀⠀⠀")
                    autod("⠀⠀⡠⠁⠀⠀⠀⠌⠀⠨⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⡁⠱⡀⠀⠀⠀⠀⠁⠀⠀")
                    autod("⠠⠁⠀⠀⠀⠀⠂⠀⠀⠨⠀⠀;⠀⠀⠀⠀⠀⠀⠀;⠀⠀⠀⢂⠀⠈⠢⡀⠀⠀⠀⠈⡂")
                    autod("                                ",dyes["gloves"],wardrobe["gloves"])
        
                    autod("⠁⠄⡀⣀⠁⠀⠀⠀⠀⢈;;;⠀⠀⠀⠀⠀⠀⠀;;;;;⠂⠀⠀⠀⠀⠁⠄⢀⠠⠀")
                    autod("      ",dyes["belt"],wardrobe["belt"])
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⢈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢁⠀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠨⠀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("    ",dyes["bottom"],wardrobe["bottom"])
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠄⠀⠀⠀⠀⠀⠀⠨⡂⠀⠀⠀⠀⠀⠀⡈⠀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠀⠂⠀⠀⠀⠀⠀⠀⢈⠄⠀⠀⠀⠀⠀⠀⢐⠀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⢀⠁⠀⠀⠀⠀⠀⠀⠐⢈⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠠⠀⠀⠀⠀⠀⠀⠀⡁⠘⠀⠀⠀⠀⠀⠀⠀⡁⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("    ",dyes["socks"],wardrobe["socks"])
                    autod("⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠂⠀⠁⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀")
                    autod("⠀⠀⠀⠀⠠⠤⠀⠉⠁⠀⠀⠀⠀⠀⠀⢈⠀⢈⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠐⢀⠀⠀⠀⠀")
                    autod("    ",dyes["shoes"],wardrobe["shoes"])
                    autod("⠀⠀⠀⠁⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠄⠁⠀⠀⠈⠀⠠⠠⠠⠠⠠⠄⠁⠀⠀⠀⠀⠀⠀⠀")
        
        
                    autod("")
                    autod("-> HABITS")
                    autod("")
                    autod("Tendencies:   -",standing_posture)
                    autod("              -",chair_posture)
                    autod("              -",floor_posture)
                    autod("              -",walking)
                    autod("              -",tic)
                    autod("              -",eating_habit)
                    autod("              -",sleeping_habit)
                    autod("              - sleeps for",av_sleeping_hour,"hours")
                    autod("              -",danger_reaction,"to danger")
                    autod("              -",voice,"voice")
                    autod("              -",talking_habit)
                    autod("              -",loving_style,"love")
                    autod("")
                    autod("Hobbies:      -",bored_habit)
                    if hobby!="no hobbies":
                        autod("              -",hobby)
                    if club!="no clubs":
                        autod("              -",club)
                    if cheer!="":
                        autod("              - attends",cheer)
                    autod("              -",friend_habit)
                    autod("              -",lover_habit)
                    autod("")
                    autod("Connections:  -",friend_num,"friends")
                    autod("              -",close_friend_num,"close friends")
                    autod("              -",work_partner_num,"coworkers")
                    autod("              -",spouse_num,"spouse")
                    autod("")
                    autod("-> PREFERENCES")
                    autod("")
                    autod("Food:",taste_food)
                    autod("Music Genre:",music_taste)
                    autod("Weather:",weather_fav)
                    autod("Colors:",color_taste)
                    autod("Story Genre:",story_taste)
                    autod(sex_taste[1]+":",sex_taste[0])
                    autod("")
                    autod("-> GOALS")
                    autod("")
                    if long_term_project!="none":
                        autod("    -",long_term_project.capitalize())
                    if career_goal!="":
                        autod("    -",career_goal)
                    if health_goal!="":
                        autod("    -",health_goal)
                    if relationship_goal!="":
                        autod("    -",relationship_goal)
                    autod("")
                    if len(process_project)>0:
                        autod(Geno+"'s trying to learn:")
                        for i in process_project:
                            autod("    -",i)
                    autod("")
                    autod("-> FANTASIES")
                    autod("")
                    autod("    -",ideal_life)
                    autod("    -",fantasy)
                    
                    #### BACKSTORY GEN
                    autod("")
                    autod("-> BACKSTORY")
                    autod("")
                    if injection_activated:
                        autod("In",birthyear,"AJ,",name,"was born to",dad["Basic Info"]["Name"],dad["Basic Info"]["Surname"],"and",mom["Basic Info"]["Name"],mom["Basic Info"]["Surname"]+".")
                    
                    autod(gender[3],"parents",parents_to_char,gender[4]+".")
                    autod("")
                    autod("Traumatic Experiences:")
                    autod("")
                    b=0
                    for i in traumas:
                        a=i[2]
                        b+=1
                        x=""
                        for j in range(40-len(i)):
                            x+=" "
                        x+="  "
                        autod(""+i[0]+" (age "+ str(i[1])+")",x,end="")
                        for j in range(a):
                            autod("●", end="")
                        for j in range(3-a):
                            autod("○", end="")
                        if a==0:
                            autod("  (Mild Impact)")
                        elif a==1:
                            autod("  (Disruption)")
                        elif a==2:
                            autod("  (Overwhelming)")
                        else:
                            autod("  (Paralyzing)")
                    if b==0:
                        autod("None!")
                    autod("")
                    autod(Geno,"was raised to be",literacy+".")
                    autod("")
                    autod("-> ROUTINE")
                    autod("")
                    b=0
                    for t in routines.keys():
                        b+=1
                        autod("At "+str(t)+" o' clock, "+geno+" will, at "+str(routines[t][0])+"%, go to the "+routines[t][1].lower()+".")
                    if b==0:
                        autod("There aren't any places",geno,"habitually frequents.")
                    autod("")
                    autod("Other daily routines:")
                    b=0
                    for r in daily_habits:
                        b+=1
                        autod("-",r)
                    autod("")
                    autod("-> FEARS")
                    autod("")
                    autod(Geno,"fears:")
                    for i in fears:
                        b+=1
                        autod("-",i)
                    autod("")
                    autod(gender[3],"petty fears are:")
                    b=0
                    for i in petty_fears:
                        b+=1
                        autod("-",i)
                    if b==0:
                        autod("Nonexistent.")
                    autod("")
                    autod("-> INSECURITIES")
                    autod("")
                    b=0
                    for i in insecurities:
                        b+=1
                        autod("-",i)
                    for i in body_ins:
                        b+=1
                        autod("-",i)
                    if b==0:
                        autod("None!")
        
                    autod("")
                    autod("-> VALUES")
                    autod("")
                    autod(">",value1.capitalize())
                    autod(">",value2.capitalize())
                    autod(">",value3.capitalize())
                    autod("")
                    autod("-> DEEP DOWN WISHES"+geno.upper()+"COULD HAVE")
                    autod("")
                    for i in needs:
                        autod(">",i)
                    autod("")
                    autod("-> SELF-IMAGE")
                    autod("")
                    autod("-",overall_view.capitalize(),"overall")
                    autod("-",self_image)
                    autod("")
                    autod("-> CODE")
                    autod("")
                    autod(character_code)
        




        ### Generation
        generate_char()
        if autocopy or autosave:
            generate_char_clipboard()
        if autocopy:
            pyperclip.copy(clipboard)
        if autosave:
            if is_dead:
                temp_save_directory=save_directory+"\\(+) "+title+" "+name+" "+surname.upper()+" "+str(age)+"(died "+str(1100-deathyear)+" years ago)"+".txt"
                with open(temp_save_directory, "w", encoding="utf-8") as f:
                    f.write(clipboard)
            else:
                temp_save_directory=save_directory+"\\"+title+" "+name+" "+surname.upper()+" "+str(age)+".txt"
                with open(temp_save_directory, "w", encoding="utf-8") as f:
                    f.write(clipboard)
        
        
        
    







    print("")
    choice = input("Command: ")









