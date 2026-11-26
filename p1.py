#* Write a function that accepts any number of integers and returns the count of positive, negative, and 
#* zero values

# def pos_neg_zero(*args):
#     pos=0
#     neg=0
#     zero=0
#     for i in args:
#         if i>0:
#             pos+=1
#         elif i<0:
#             neg+=1
#         else:
#             zero+=1

#     return pos,neg,zero

# cnt_pos,cnt_neg,cnt_zero= pos_neg_zero(10,11,-2,-5,0,21,-15,0)
# print(cnt_pos)
# print(cnt_neg)
# print(cnt_zero)

#* Write a function that accepts any number of numeric arguments and returns the mode (most frequently 
#* occurring value). If multiple modes exist, return any one of them.

def most_freq(*args):
    dict={}
    for i in args:
        if i in dict:
            dict[i]+=1
        else:
            dict[i]=1

    freq=0
    val=0
    for i, key in dict.items():
        if key>freq:
            val=i
            freq=key

    return val

result=most_freq(10,10,10,10,2,2,10,3,9,10,9,2,2)
print(result)