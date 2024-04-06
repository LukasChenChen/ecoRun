//generate requests based on zipf distribution.

#include "ns3/core-module.h"
#include "ns3/network-module.h"
#include "ns3/internet-module.h"
#include "ns3/point-to-point-module.h"
#include "ns3/applications-module.h"

#include "ns3/zipf.h"
#include "ns3/myAlgorithm.h"



using namespace ns3;

NS_LOG_COMPONENT_DEFINE ("create-requests");

//<node_id, reqNum>
void writeFile(std::string fileName, std::map<int, int> req_map){
    std::ofstream outfile;

    outfile.open(fileName, std::ofstream::app);

    if(outfile.is_open())
    { 
     
      for (int i = 1; i <= req_map.size(); i++){
          auto it = req_map.find(i);

          if (it == req_map.end()){
              NS_LOG_ERROR("cannot find the node number " << i);
              break;
          }

          outfile << it->second;
          if(i != req_map.size())
          {
              outfile << ',';
          }
    
      }

      outfile << std::endl;
      outfile.close();
    }
}



int
main (int argc, char *argv[])
{
   LogComponentEnable ("MyAlgorithm", LOG_LEVEL_INFO);
   LogComponentEnable ("Zipf", LOG_LEVEL_INFO);

   CommandLine cmd;

   

   MyAlgorithm ma;
   ma.loadConfig("config/config.txt");
   ma.loadTopo();
   ma.initFuncMap();
   ma.loadRequest();

   int slotNum = 72;//how many slot we want

   cmd.AddValue ("slot", "number of time slot", slotNum);

   float beta = 0.5;

   cmd.AddValue ("beta", "zipf beta", beta);

   cmd.Parse (argc, argv);
   ma.m_cfg.Beta = beta;
   ma.m_cfg.SlotNum = slotNum;


   std::string fileName = "config/requests-" + std::to_string(ma.m_cfg.Beta) +".csv";

    // Generate and output zipf random variables

    //for different type of requests
    for(auto const& typeRequests : ma.m_req_num){
        NS_LOG_INFO("iterate typeRequests: " << typeRequests.first);
        
        int type = typeRequests.first;
        ReqNumMap reqNumMap = typeRequests.second;

        std::ofstream outfile;

        outfile.open(fileName, std::ofstream::app);

        if(outfile.is_open())
        { 
        outfile << "funcType";
        outfile << ",";
        outfile << typeRequests.first;
        outfile << "\n";
        outfile.close();
        }

        //time slot start from 1
        // for(int i = 1; i <= reqNumMap.size(); i++){
        for(int i = 1; i <= ma.m_cfg.SlotNum; i++){

                auto it = reqNumMap.find(i);
                if(it == reqNumMap.end()){
                    NS_LOG_ERROR(" createRequests breaks!!!");
                    break;
                }

                int totalReqNum = it->second;
                
                //number of nodes, beta, and max mum
                //get the number of requests for each node
                std::map<int, int> req_map = ma.genZipfNum(ma.m_map.size(), ma.m_cfg.Beta, totalReqNum/(ma.m_map.size()));

                
                
                NS_LOG_LOGIC(" createRequest---------");
                writeFile(fileName, req_map);
               
        }
        

    }

}