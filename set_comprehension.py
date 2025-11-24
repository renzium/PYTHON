# {<expression>  for x in <sequence> if <condition>}
set_data = { x for x in range(10,20) if x not in (12,14,16)}
print("Set comprehension: ", set_data)