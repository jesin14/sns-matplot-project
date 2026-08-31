import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("titanic")

fig, axes = plt.subplots(3,2,figsize=(14,14),layout = "constrained")


sns.countplot(data=df, x="embarked", hue="sex", palette="Set2",ax=axes[0,0])

sns.swarmplot(data=df, x="pclass",y="age", hue="sex", dodge=True, size=3, ax=axes[0,1])

gender = df["sex"].value_counts()
axes[1,0].pie(gender,labels=gender.index, autopct="%1.1f%%", explode = (0.1,0))
axes[1,0].axis('equal')
cols = ["age", "fare", "pclass", "sibsp", "parch", "survived"]
sns.heatmap(df[cols].corr(),annot=True,cmap="coolwarm", fmt=".2f", ax=axes[1,1])

sns.violinplot(data=df, x="pclass",y="fare",hue="sex",split=True, ax=axes[2,0])

sns.scatterplot(data=df, x="age", y="fare", hue="survived",ax=axes[2,1])

axes[0, 0].set_title("1. Passenger Count by Embarked Port")
axes[0, 1].set_title("2. Age Distribution across Classes")
axes[1, 0].set_title("3. Gender Distribution")
axes[1, 1].set_title("4. Correlation Matrix")
axes[2, 0].set_title("5. Fare Distribution by Class")
axes[2, 1].set_title("6. Age vs Fare (by Survival)")


plt.show()
