// Using Greedy initially sort the item descending order based on height of individual, and when the heights are same , ascending order based on number of persons in front. 
//and after that add values in result list position based of number of people stadning infront.

//O(n2) time complexity
// No extra space , O(n) space complexity using additional list space

class Solution {
    public int[][] reconstructQueue(int[][] people) {
        Arrays.sort(people, (a,b) -> {
         if(a[0] == b[0]) {
            return a[1]-b[1];
         } else {
            return b[0]-a[0];
         }
    }
         );
         
        List<int[]> result = new ArrayList<>();

        for(int[] p : people){
            result.add(p[1], p);
        }
        return result.toArray(new int[0][0]);
    }
}
