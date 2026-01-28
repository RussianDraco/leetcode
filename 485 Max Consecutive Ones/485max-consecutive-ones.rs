use std::cmp;

impl Solution {
    pub fn find_max_consecutive_ones(nums: Vec<i32>) -> i32 {
        let mut cur_num = 0;
        let mut max_num = 0;

        for n in &nums {
            if *n == 1 {
                cur_num += 1;
            } else {
                max_num = cmp::max(cur_num, max_num);
                cur_num = 0;
            }
        }

        cmp::max(cur_num, max_num)
    }
}