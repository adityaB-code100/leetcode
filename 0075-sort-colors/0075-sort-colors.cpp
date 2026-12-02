class Solution {
public:
    void sortColors(vector<int>& nums) {
        unordered_map<int,int> mp;
        for(auto n: nums){
            mp[n]+=1;
        }

        for(auto &n:nums){
            if(mp[0]>0){
                n=0;
                mp[0]--;
            }else if(mp[1]>0){
                n=1;
                mp[1]--;
            }else{
                n=2;
            }
        }
    }
};