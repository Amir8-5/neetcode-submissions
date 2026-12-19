class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        int n = strs.length;
        Map<String, List<String>> groups = new HashMap<>();

        for (String s: strs) {
            int[] count = new int[26];

            for (char c: s.toCharArray()) {
                count[c-'a'] += 1;
            }

            String k = Arrays.toString(count);
            groups.computeIfAbsent(k, b -> new ArrayList<>()).add(s); 
        }

        return new ArrayList<>(groups.values());
        

    }
}
