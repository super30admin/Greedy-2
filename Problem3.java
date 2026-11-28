//Partition Labels
// using greedy map and set to identify the elements are done iterating and removing from the set .

// O(n) time complexity
// O(1) auxillary space complexity at most holds 26 characters
class Solution {
    public List<Integer> partitionLabels(String s) {

        HashMap<Character,Integer> map = new HashMap<>();
        HashSet<Character> set = new HashSet<>();
        List<Integer> arr = new ArrayList<>();

        for(int i = 0; i< s.length(); i++){
            char c = s.charAt(i);
            map.put(c,map.getOrDefault(c, 0)+1);
        }

        int count = 0;

        for(int i = 0; i<s.length(); i++){
            char c = s.charAt(i);
            count++;
            int remaining = map.get(c) -1;
            map.put(c, remaining);

            if(remaining != 0){
                set.add(c);
            } else {
                set.remove(c);
            }

            if(set.size() == 0){
                arr.add(count);
                count = 0;


            }
        }
        return arr;
    }
}


