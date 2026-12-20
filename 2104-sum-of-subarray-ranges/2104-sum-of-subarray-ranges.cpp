class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        long long res=0;
        int n=nums.size();

        for(int i=0;i<n;i++){
            int s=nums[i],l=nums[i];
            for(int j=i+1;j<n;j++){
                s=min(s,nums[j]);
                l=max(l,nums[j]);

                res+=(l-s);
            }
        }

        return res;
    }
};