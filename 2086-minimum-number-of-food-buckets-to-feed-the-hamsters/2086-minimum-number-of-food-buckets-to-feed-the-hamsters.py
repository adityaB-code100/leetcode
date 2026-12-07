
class Solution(object):
    def minimumBuckets(self, hamsters):
        n = len(hamsters)
        feed = [0] * n

        for i in range(n):

            if hamsters[i] == 'H':

                # Already has bucket on left
                if i > 0 and feed[i-1] == 1:
                    continue

                # Place bucket on right
                if i < n-1 and hamsters[i+1] == '.':
                    feed[i+1] = 1

                # Otherwise place bucket on left
                elif i > 0 and hamsters[i-1] == '.':
                    feed[i-1] = 1

                # No place for bucket
                else:
                    return -1

        return feed.count(1)
