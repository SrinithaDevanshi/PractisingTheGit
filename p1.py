heights=[5, 6, 7, 4, 1]
max_area=0
for i in range(len(heights)):
    min_height=heights[i]
    for j in range(i,len(heights)):
        min_value=min(min_height,heights[j])
        width=j-i+1
        area=min_value*width
        max_area=max(max_area,area)
print(max_area)
        
        
    
