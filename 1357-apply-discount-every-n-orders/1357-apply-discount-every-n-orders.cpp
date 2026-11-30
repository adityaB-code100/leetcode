class Cashier {
public:
    int n,d,count;
    
    unordered_map<int,int> map;
    Cashier(int n, int discount, vector<int>& products, vector<int>& prices) {
        this->n=n;
        this->d=discount;
        this->count=0;
        int k=products.size();
        for(int i=0;i<k;i++){
            this->map[products[i]]=prices[i];
        }

        
    }
    
    double getBill(vector<int> product, vector<int> amount) {
        double bill=0.0;
        this->count++;
        int k=product.size();
        for(int i=0;i<k;i++){
            bill+=(double)(amount[i]*(this->map[product[i]]));
        }
        // cout<<bill;
        if((this->count%this->n)==0){
            bill=bill*((100-(this->d))/100.0);
        }
        
        return bill;
    }
};

/**
 * Your Cashier object will be instantiated and called as such:
 * Cashier* obj = new Cashier(n, discount, products, prices);
 * double param_1 = obj->getBill(product,amount);
 */