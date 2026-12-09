/**
 * Definition of Interval:
 * public class Interval {
 *     public int start, end;
 *     public Interval(int start, int end) {
 *         this.start = start;
 *         this.end = end;
 *     }
 * }
 */

class Solution {
    public int minMeetingRooms(List<Interval> intervals) {
        
        List<Integer> starts = new ArrayList<Integer>();
        List<Integer> ends = new ArrayList<Integer>();
        for (Interval inte: intervals) {
            starts.add(inte.start);
            ends.add(inte.end);
        }
        starts.sort(Comparator.naturalOrder());
        ends.sort(Comparator.naturalOrder());

        int curFinish = 0;
        int res = 0;
        int curMeets = 0;
        int s =0;
        int e=0;
        while (s < starts.size()) {
            if (starts.get(s) < ends.get(e)) {
                curMeets += 1;
                s += 1;
            } else {
                curMeets -= 1;
                e += 1;
            }
            res = Math.max(res, curMeets);

        }
        return res;
    }
}
