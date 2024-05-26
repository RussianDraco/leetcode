public class Solution {
    public int RemoveDuplicates(int[] nums) {
        List<int> dups = new List<int>();

        for (int i = 0; i < nums.Length; i++) {
            if (!dups.Contains(nums[i])) {
                dups.Add(nums[i]);
            }
        }

        for (int i = 0; i < dups.Count; i++) {
            nums[i] = dups[i];
        }

        return dups.Count;
    }
}