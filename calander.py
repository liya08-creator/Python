MONTHS = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

ETH_MONTHS = [
    "Meskerem","Tikimt","Hidar","Tahisas","Tir","Yekatit",
    "Megabit","Miazia","Ginbot","Sene","Hamle","Nehase","Pagume"
]

DAYS = [31,28,31,30,31,30,31,31,30,31,30,31]


def is_gregorian(y,m,d):
    if y>1752: return True
    if y<1752: return False
    if m>9: return True
    if m<9: return False
    return d>=14


def julian_leap(y):
    if y<=7: return False
    return y%4==0


def gregorian_leap(y):
    return y%400==0 or (y%4==0 and y%100!=0)


def days_in_month(y,m):
    if m!=2: return DAYS[m-1]
    if is_gregorian(y,m,1):
        return 29 if gregorian_leap(y) else 28
    return 29 if julian_leap(y) else 28


def weekday(y,m,d):
    Y,M=y,m
    if M<3:
        M+=12; Y-=1
    if is_gregorian(y,m,d):
        K=Y%100; J=Y//100
        h=(d+(13*(M+1))//5+K+K//4+J//4+5*J)%7
    else:
        h=(d+(13*(M+1))//5+Y+Y//4+5)%7
    return (h+6)%7


def eth_leap(y):
    return (y+1)%4==0


def ethiopian_new_year_day(g_year):
    # sep12account
    return 12 if gregorian_leap(g_year+1) else 11


def to_ethiopian(y,m,d):
    new_year = ethiopian_new_year_day(y)
    eth_year = y-8 if (m,d)<(9,new_year) else y-7

    total=d
    for i in range(1,m):
        total+=days_in_month(y,i)
    total-=new_year

    if total<0:
        eth_year-=1
        total+=366 if eth_leap(eth_year) else 365

    return eth_year, total//30, total%30+1


def print_month(y,m):
    dim=days_in_month(y,m)
    skip=range(3,14) if y==1752 and m==9 else []

    _,em1,_=to_ethiopian(y,m,1)
    _,em2,_=to_ethiopian(y,m,dim)

    print(f"\n{MONTHS[m-1]:<12} {ETH_MONTHS[em1]}-{ETH_MONTHS[em2]}")
    print("|-----------------------------------------------------------|")
    print("|Sun  |Mon  |Tue  |Wed  |Thu  |Fri  |Sat  |")
    print("|-----------------------------------------------------------|")

    start=weekday(y,m,1)
    day=1

    while day<=dim:
        row1="|"
        row2="|"
        for i in range(7):
            if (day==1 and i<start) or day>dim or day in skip:
                row1+="     |"
                row2+="     |"
            else:
                row1+=f"{day:>3}  |"
                _,_,ed=to_ethiopian(y,m,day)
                row2+=f"{ed:>3}  |"
                day+=1
        print(row1)
        print(row2)
        print("|-----------------------------------------------------------|")


def main():
    while True:
        year=int(input("Enter a year (Julian or Gregorian): "))
        print(f"\nGregorian Year: {year}     Ethiopian Years: {year-8} - {year-7}")
        for m in range(1,13):
            print_month(year,m)
        if input("\nContinue? (y/n): ").lower()!="y":
            break


main()