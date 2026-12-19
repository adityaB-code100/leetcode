class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        int n=s.size();
        int i=0,k=0;
        string res="";

        while(i!=n & k<words.size()){
            res+=words[k];
            k++;
            i=res.size();
        }
        if(res==s){
            return true;
        }else{
            return false;
        }
    }
};