class Solution {
public:
    int numRescueBoats(vector<int>& people, int limit) {
        sort(people.begin(),people.end());
        int count=0;
        int left=0;
        int right=people.size()-1;
        if(right==0){
            return 1;
        }

        while(left<=right){
            if(left==right){
                count+=1;
                break;
            }else{
                if(people[left]+people[right]<=limit){
                    right-=1;
                    left+=1;
                }else{
                    right-=1;
                }
                count+=1;
            }

        }return count;

    }
};