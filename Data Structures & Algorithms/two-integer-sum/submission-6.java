class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> ind = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            ind.put(nums[i], i);
        }
        System.out.println(ind);

        for (int i = 0; i < nums.length; i++) {
            Integer val = ind.get(target-nums[i]);
            System.out.println(i);
            System.out.println(val);
            if (val != null && val != i) {
                return new int[]{i, val};
            }
        }
        return new int[]{-1, -1};

    }
}
