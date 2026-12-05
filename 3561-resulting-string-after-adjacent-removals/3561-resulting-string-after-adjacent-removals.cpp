class Solution {
public:
    string resultingString(string s) {
        string res="";
        if(s.size()==1){
            return s;
        }
        int n=s.size();
        for(int i=0;i<n;i++){
            if(res.size()>0){
                char back=res[res.size()-1];
                if((abs(back-s[i])==1)||(back=='a' && s[i]=='z') ||(back=='z' && s[i]=='a')){
                    if(res.size()==1){
                        res="";
                    }else{
                        res.pop_back();
                    }
                }else{
                    res+=s[i];
                }
            }else{
                 res+=s[i];
            }
        }
        
        return res;
    }
};  