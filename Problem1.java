
//task scheduler
//greedy
//o(n) time complexity  and o(n) spACE Complexity

class Solution {
    public int leastInterval(char[] tasks, int n) {

        HashMap<Character, Integer> freq = new HashMap<>();
        int maxFreq = 0;
        int maxCount = 0;

        for(char task : tasks){
            freq.put(task, freq.getOrDefault(task, 0)+ 1);
            maxFreq = Math.max(maxFreq, freq.get(task));

        }

        for(char task: freq.keySet()){
            if(freq.get(task) == maxFreq){
                maxCount++;
            }
        }

        int partitions = maxFreq - 1;
        int availableSlots = partitions * (n-(maxCount-1));
        int pending = tasks.length - (maxFreq * maxCount);
        int idle = Math.max(0, availableSlots - pending);


        return tasks.length + idle;
    }
}
