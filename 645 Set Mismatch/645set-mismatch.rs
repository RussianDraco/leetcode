use std::collections::HashSet;

impl Solution {
    pub fn find_error_nums(nums: Vec<i32>) -> Vec<i32> {
        let mut set = HashSet::new();
        let mut out = Vec::new();

        for i in 0..nums.len() {
            if !(set.insert(nums[i])) {
                out.push(nums[i]);
            }
        }

        for n in 1_i32..((nums.len()+1) as i32) {
            if !(set.contains(&n)) {
                out.push(n);
                break;
            }
        }

        out
    }
}