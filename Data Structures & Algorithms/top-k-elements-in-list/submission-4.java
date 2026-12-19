class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        PriorityQueue<int[]> top = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));

        Map<Integer, Integer> count = new HashMap<>();

        for (int num: nums) {
            count.put(num, count.getOrDefault(num, 0) + 1);
        }  

        
        for (int num: nums) {
            if (!count.containsKey(num)) {
                continue;
            }
            int[] val = {count.get(num), num};
            count.remove(num);
            System.out.println(""+ val[0] + ", " + val[1]);
            top.offer(val);
        }

        int[] res = new int[k];
        for (int i = 0; i < k; i ++) {
            int[] temp = top.poll();
            if (temp != null) {
                res[i] = temp[1];
            }
        }

        return res;
    }
}
