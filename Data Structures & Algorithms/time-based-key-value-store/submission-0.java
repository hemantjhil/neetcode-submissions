class TimeMap {

    private record Pair(int key,String val){}
    private Map<String,List<Pair>> map;

    public TimeMap() {
        map=new HashMap<>();
    }
    
    public void set(String key, String value, int timestamp) {
        map.computeIfAbsent(key,k->new ArrayList<>()).add(new Pair(timestamp,value));
        
    }
    
    public String get(String key, int timestamp) {
        List<Pair> res=map.getOrDefault(key,new ArrayList<>());

        int left=0,right=res.size()-1;
        String output="";
        while(left<=right){
            int mid=left+(right-left)/2;
            if(res.get(mid).key<=timestamp){
                output=res.get(mid).val();
                left=mid+1;
            }else{
                right=mid-1;
            }
        }
        return output;

        
    }
}
