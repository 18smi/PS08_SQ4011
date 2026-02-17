from datetime import date
import inflect
import sys


def main():
    DOB = input("DOB (yyyy-mm-dd)\n").split('-')

    try:
        DOB[0] = int(DOB[0])
        DOB[1] = int(DOB[1])
        DOB[2] = int(DOB[2])

        if DOB[1] == 1 or DOB[1] == 3 or DOB[1] == 5 or DOB[1] == 7 or DOB[1] == 8 or DOB[1] == 10 or DOB[1] == 12:
            if DOB[2] > 31 or DOB[2] < 1:
                sys.exit()
        elif DOB[1] == DOB[1] == 4 or DOB[1] == 6 or DOB[1] == 9 or DOB[1] == 11:
            if DOB[2] > 30 or DOB[2] < 1:
                sys.exit()
        elif DOB[1] == 2:
            if DOB[2] > 29 or DOB[2] < 1:
                sys.exit()
        else:
            sys.exit()

        todays_date = date.today()
        DOB = date(DOB[0], DOB[1], DOB[2])

        print(inflect.engine().number_to_words((todays_date - DOB).days * 1440))
        


    except:
        sys.exit()
   



if __name__ == "__main__":
    main()