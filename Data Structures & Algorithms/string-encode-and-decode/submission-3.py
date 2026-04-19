class Solution:

    def encode(self, strs: List[str]) -> str:
        concat_string=""
        length_string=""
        for i in strs:
            concat_string += i
            length_string += str(len(i))+"/"
        
        return concat_string + "string_separator" + length_string[:-1]

    def decode(self, s: str) -> List[str]:
        if s == "string_separator":
            return []
        lens = [int(x) for x in s.split("string_separator")[-1].split("/")]
        temp_list = []
        print(lens)

        l_point = 0
        for num in lens:
            if num == 0:
                temp_list.append("")
            else:
                temp_list.append(s[l_point:l_point+num])
                l_point += num 
        
        return temp_list

            