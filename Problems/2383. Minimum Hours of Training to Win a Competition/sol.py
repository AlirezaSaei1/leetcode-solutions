class Solution:
    def minNumberOfHours(self, initialEnergy: int, initialExperience: int, energy: list[int], experience: list[int]) -> int:
        n = len(energy)
        nrg = initialEnergy
        exp = initialExperience
        hours = 0

        for i in range(n):
            if not (nrg > energy[i] and exp > experience[i]):
                if nrg <= energy[i]:
                    diff = (energy[i] - nrg + 1)
                    hours += diff
                    nrg += diff

                if exp <= experience[i]:
                    diff = (experience[i] - exp + 1)
                    hours += diff
                    exp += diff

            nrg -= energy[i]
            exp += experience[i]

        return hours