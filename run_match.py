from kaggle_environments import make 
import main 
env = make("kaggriculture", configuration={"episodeSteps": 720}, debug=True) 
env.run([main.agent, "random"]) 
print("Baseline agent match completed successfully!") 
