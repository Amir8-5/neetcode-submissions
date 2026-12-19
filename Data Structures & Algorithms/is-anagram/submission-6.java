class Solution {
    public boolean isAnagram(String s, String t) {

        if (s.length() != t.length()) {
            return false;
        }

        int[] sch = new int[26];
        int[] tch = new int[26];

        for (int i = 0; i < s.length(); i++) {
            char sc = s.charAt(i);
            char tc = t.charAt(i);
            sch[sc-'a'] += 1;
            tch[tc-'a'] += 1;
        }
        return Arrays.equals(tch,sch);

    }
}
