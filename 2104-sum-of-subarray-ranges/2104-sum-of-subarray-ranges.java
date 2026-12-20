class Solution {
    public long subArrayRanges(int[] nums) {
        long res=0;
        int n=nums.length;

        for(int i=0;i<n;i++){
            int s=nums[i];
            int l=nums[i];

            for(int j=i+1;j<n;j++){
                s=Math.min(s,nums[j]);
                l=Math.max(l,nums[j]);
                res+=(long)(l-s);
            }
        }
        return res;
    }
}