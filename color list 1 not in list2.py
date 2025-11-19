color_list1=["red","green","blue","yellow"]
color_list2=["blue","black","green"]
unique_colors=[]
for color in color_list1:
    if color not in color_list2:
        unique_colors.append(color)
print("color in                                                                                                                                                                                                                                                                                                         list1 not in list2:",unique_colors)